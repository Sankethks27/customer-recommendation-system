"""Historical item-item collaborative filtering for binary positive purchase pairs.

The caller supplies only permitted historical pairs and canonical item codes.
Training user rows are transient; the deployable approach uses an item-only
neighbor graph and visitor-selected products, not real customer profiles.
"""
import numpy as np
import pandas as pd
from scipy import sparse

DEFAULT_CONFIG={'max_neighbors':100,'min_common_buyers':2,'shrinkage':10.0,'block_size':128}

def make_binary_matrix(history, catalog):
    """Build CSR (historical user x sorted item), exactly one 1 per unique pair."""
    p=history[['customer_id','stock_code']].copy()
    if p.isna().any().any():raise ValueError('Missing pair identifiers')
    p=p.astype(str)
    if p.duplicated().any() or (p=='').any().any():raise ValueError('Expected unique nonempty binary pairs')
    users=sorted(p.customer_id.unique().tolist());codes=sorted(map(str,catalog))
    if not users or not codes or len(codes)!=len(set(codes)) or set(codes)!=set(p.stock_code):
        raise ValueError('Historical catalog must equal observed products')
    uidx={u:j for j,u in enumerate(users)};iidx={i:j for j,i in enumerate(codes)}
    row=p.customer_id.map(uidx).to_numpy(dtype=np.int64);col=p.stock_code.map(iidx).to_numpy(dtype=np.int64)
    x=sparse.csr_matrix((np.ones(len(p),dtype=np.int32),(row,col)),shape=(len(users),len(codes)))
    x.sort_indices()
    return x,users,codes

def fit_item_neighbors(x,codes,config=None):
    """Blockwise co-purchase counts, cosine, support shrinkage, top neighbors.
    S[a,b] = cos(a,b) * shared/(shared+shrinkage) for sufficiently supported
    pairs; diagonal removed. Keep at most max_neighbors outgoing edges per
    source item, tie-break by canonical code. After pruning graph is directed.
    No full dense item-item similarity matrix is allocated.
    """
    cfg=dict(DEFAULT_CONFIG)
    if config:cfg.update(config)
    k=cfg['max_neighbors'];minimum=cfg['min_common_buyers'];shrink=cfg['shrinkage'];block=cfg['block_size']
    if any(not isinstance(v,(int,np.integer)) or v<1 for v in (k,minimum,block)) or not np.isfinite(shrink) or shrink<0:
        raise ValueError('Invalid neighbor parameters')
    codes=np.asarray(codes,dtype=str)
    if x.shape[1]!=len(codes) or len(set(codes))!=len(codes):raise ValueError('Mismatched item ordering')
    x=sparse.csr_matrix(x,dtype=np.int32);x.sort_indices()
    if x.nnz==0 or not np.all(x.data==1):raise ValueError('Expected binary purchase matrix')
    support=np.asarray(x.sum(axis=0)).ravel().astype(np.int64)
    if (support<=0).any():raise ValueError('Zero-support historical item')
    data=[];indices=[];indptr=[0]
    for start in range(0,len(codes),block):
        end=min(start+block,len(codes))
        co=(x[:,start:end].T @ x).tocsr()
        for local in range(end-start):
            src=start+local;lo,hi=co.indptr[local:local+2]
            cols=co.indices[lo:hi];counts=co.data[lo:hi].astype(np.float64)
            keep=(cols!=src)&(counts>=minimum);cols=cols[keep];counts=counts[keep]
            values=counts/np.sqrt(float(support[src])*support[cols].astype(float))
            values*=counts/(counts+shrink)
            order=np.lexsort((codes[cols],-values))[:k]
            indices.extend(cols[order].tolist());data.extend(values[order].tolist());indptr.append(len(indices))
    graph=sparse.csr_matrix((np.array(data,dtype=float),np.array(indices,dtype=np.int32),np.array(indptr,dtype=np.int64)),shape=(len(codes),len(codes)))
    graph.sort_indices()
    return graph,support

def collaborative_scores(graph, item_index, selected_items):
    """Mean outgoing similarity over all distinct known selected products."""
    known=sorted(set(map(str,selected_items))&set(item_index))
    if not known:return np.zeros(graph.shape[1],dtype=float)
    rows=[item_index[i] for i in known]
    scores=np.asarray(graph[rows].sum(axis=0)).ravel()/len(rows)
    if not np.isfinite(scores).all():raise ValueError('Nonfinite scores')
    return np.clip(scores,0,1)

def recommend_collaborative(codes, graph, item_index, selected_items, popularity_order, k=10):
    """Positive score desc/code asc; zero-score slots filled by train popularity."""
    if not isinstance(k,(int,np.integer)) or k<=0:raise ValueError('k must be positive')
    codes=np.asarray(codes,dtype=str)
    if graph.shape!=(len(codes),len(codes)) or len(item_index)!=len(codes) or len(popularity_order)!=len(codes):
        raise ValueError('Misaligned catalog')
    seen=set(map(str,selected_items));scores=collaborative_scores(graph,item_index,seen)
    positive=np.flatnonzero((scores>0)&~np.isin(codes,list(seen)))
    ordering=positive[np.lexsort((codes[positive],-scores[positive]))]
    result=[(str(codes[i]),float(scores[i]),'collaborative') for i in ordering[:k]]
    used=seen|{i for i,_,_ in result}
    if len(result)<k:
        for i in popularity_order:
            i=str(i)
            if i not in used:
                result.append((i,float(scores[item_index[i]]),'popularity_fallback'));used.add(i)
                if len(result)==k:break
    return result
