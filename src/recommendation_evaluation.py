"""Shared, deterministic offline evaluation for novel-item recommendation.

Inputs must already have been partitioned by a global chronological cutoff.
No file IO: later models use the same helpers and matching evaluation cohort.
All customer-level outputs are local-only.
"""
from collections.abc import Mapping
import numpy as np
import pandas as pd

KEYS = ['customer_id', 'stock_code']
METRICS = ['precision', 'recall', 'hit_rate', 'map', 'ndcg']

def _pairs(frame):
    if not set(KEYS).issubset(frame.columns):
        raise ValueError('Missing pair keys')
    p = frame[KEYS].copy()
    if p.isna().any().any() or p.duplicated().any():
        raise ValueError('Expected unique, nonmissing binary pairs')
    p['customer_id'] = p['customer_id'].astype(str)
    p['stock_code'] = p['stock_code'].astype(str)
    if p.duplicated().any() or (p == '').any().any():
        raise ValueError('Invalid canonical identifiers')
    return p

def make_profiles(history):
    return {str(u): frozenset(g['stock_code']) for u, g in _pairs(history).groupby('customer_id', sort=True)}

def build_popularity(history, catalog):
    p = _pairs(history)
    codes = sorted(str(i) for i in catalog)
    if len(codes) != len(set(codes)) or set(codes) != set(p.stock_code):
        raise ValueError('Catalog must exactly equal historically observed products')
    out = p.groupby('stock_code', sort=False).size().rename('distinct_customers').reset_index()
    out = out.sort_values(['distinct_customers','stock_code'], ascending=[False,True], kind='stable').reset_index(drop=True)
    out.insert(0,'rank',np.arange(1,len(out)+1,dtype=int))
    return out

def make_evaluation_context(history, future, catalog):
    """Common cohort: known user with >=1 distinct novel in-catalog purchase.
    Pair categories are mutually exclusive; cold-user category has priority.
    Customer reasons: cold user, repeat-only, novel but none in catalog, eligible.
    """
    profiles = make_profiles(history)
    catalog = frozenset(map(str,catalog))
    historical_items = frozenset(i for items in profiles.values() for i in items)
    if historical_items != catalog:
        raise ValueError('Historical catalog does not match historical pairs')
    labels = _pairs(future)
    known = labels.customer_id.isin(profiles)
    in_catalog = labels.stock_code.isin(catalog)
    seen = np.fromiter((i in profiles.get(u,()) for u,i in labels[KEYS].itertuples(index=False,name=None)),dtype=bool,count=len(labels))
    labels['known_user'] = known.to_numpy()
    labels['in_catalog'] = in_catalog.to_numpy()
    labels['previously_purchased'] = seen
    labels['pair_category'] = np.select([~known,seen,~in_catalog],['cold_user','repeat_purchase','cold_item_known_user'],default='relevant_novel_in_catalog')
    rel = labels.loc[labels.pair_category.eq('relevant_novel_in_catalog'),KEYS].sort_values(KEYS).reset_index(drop=True)
    relevant = {u:frozenset(g.stock_code) for u,g in rel.groupby('customer_id',sort=True)}
    records=[]
    for u,g in labels.groupby('customer_id',sort=True):
        n_rel=len(relevant.get(u,()))
        status='eligible' if n_rel else ('cold_user' if u not in profiles else ('repeat_only' if g.previously_purchased.all() else 'no_novel_in_catalog'))
        records.append({'customer_id':u,'status':status,'history_size':len(profiles.get(u,())),'future_pairs':len(g),'relevant_items':n_rel,'candidate_count':len(catalog)-len(profiles.get(u,()))})
    cohort=pd.DataFrame(records,columns=['customer_id','status','history_size','future_pairs','relevant_items','candidate_count'])
    return {'profiles':profiles,'catalog':catalog,'labels':labels,'relevant_pairs':rel,'relevant':relevant,'cohort':cohort,'eligible_users':sorted(relevant)}

def recommend_popular(ranking, seen=(), k=10):
    if not isinstance(k,(int,np.integer)) or k<=0:
        raise ValueError('k must be a positive integer')
    seen=frozenset(map(str,seen))
    # ranking is in stable global order (distinct buyers desc, stock code asc).
    result=[]
    for item in ranking:
        item=str(item)
        if item not in seen:
            result.append(item)
            if len(result)==k:break
    return result

def ranking_metrics(recommendations, relevant, k):
    """Binary relevance; precision denominator K even for shorter lists.
    AP denominator min(K, number of relevant items); ideal DCG same truncation.
    """
    if k<=0 or not relevant:
        raise ValueError('Positive k and nonempty relevance required')
    top=list(recommendations[:k])
    if len(top)!=len(set(top)):
        raise ValueError('Duplicate recommendations')
    hit=np.array([i in relevant for i in top],dtype=float)
    h=int(hit.sum())
    discounts=1/np.log2(np.arange(2,len(top)+2,dtype=float))
    ideal=(1/np.log2(np.arange(2,min(k,len(relevant))+2,dtype=float))).sum()
    ap=float((np.cumsum(hit)/np.arange(1,len(hit)+1)*hit).sum()/min(k,len(relevant)))
    return {'precision':h/k,'recall':h/len(relevant),'hit_rate':float(h>0),'map':ap,'ndcg':float(hit@discounts/ideal),'hits':h,'returned':len(top)}

def evaluate_rankings(context, rankings:Mapping, k_values=(5,10,20)):
    """Evaluate full available candidate catalog, no sampled negatives.
    rankings must have one ordered list per eligible user, enough to fill
    min(max(K), candidate count), without seen/out-of-catalog/duplicate items.
    """
    ks=sorted(set(k_values))
    if not ks or any(not isinstance(k,(int,np.integer)) or k<=0 for k in ks):
        raise ValueError('Invalid cutoff')
    users=context['eligible_users']; catalog=context['catalog']; profiles=context['profiles']; relevant=context['relevant']
    if not users or set(rankings)!=set(users):
        raise ValueError('Ranking keys must exactly match the nonempty eligible cohort')
    records=[]; exposure={k:set() for k in ks}
    for u in users:
        rec=list(rankings[u]); seen=profiles[u]
        expected=min(max(ks),len(catalog-seen))
        if len(rec)!=expected or len(set(rec))!=len(rec) or not set(rec)<=catalog-seen:
            raise ValueError('Ranking is not a full unique unseen candidate prefix')
        for k in ks:
            m=ranking_metrics(rec,relevant[u],k)
            exposure[k].update(rec[:k])
            records.append({'customer_id':u,'k':k,'history_size':len(seen),'relevant_items':len(relevant[u]),**m})
    detail=pd.DataFrame(records)
    agg=[]
    for k in ks:
        g=detail.loc[detail.k.eq(k)]
        agg.append({'k':k,'evaluated_users':len(g),**{m:float(g[m].mean()) for m in METRICS},
                    'catalog_coverage':len(exposure[k])/len(catalog),
                    'unique_recommended_items':len(exposure[k]),'catalog_items':len(catalog),
                    'total_hits':int(g.hits.sum()),'total_recommendations':int(g.returned.sum()),
                    'list_fill_rate':float(g.returned.sum()/(len(g)*k))})
    return pd.DataFrame(agg),detail
