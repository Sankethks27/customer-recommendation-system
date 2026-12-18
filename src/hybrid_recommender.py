"""Validation-tuned weighted hybrid ranking; no data loading or model fitting here.

Input score arrays follow the same canonical historical item order. Normalize
each component by its largest positive unseen score, with zero vector for no
positive matches, then blend using a fixed content weight. Popularity fills
zero-score slots only. No real customer ID is required by the API.
"""
import numpy as np

def unseen_mask(codes, selected):
    return ~np.isin(np.asarray(codes,dtype=str),list(set(map(str,selected))))

def normalize_unseen(scores, available):
    a=np.asarray(scores,dtype=float).ravel();m=np.asarray(available,dtype=bool)
    if a.shape!=m.shape or not np.isfinite(a).all() or (a<0).any():
        raise ValueError('Invalid score vector or candidate mask')
    out=np.zeros_like(a)
    peak=float(a[m].max()) if m.any() else 0.
    if peak>0:out[m]=a[m]/peak
    return out

def blend_scores(content_scores, collaborative_scores, available, content_weight):
    w=float(content_weight)
    if not np.isfinite(w) or not 0<=w<=1:raise ValueError('Content weight must be in [0,1]')
    return w*normalize_unseen(content_scores,available)+(1-w)*normalize_unseen(collaborative_scores,available)

def rank_scores(codes, scores, available, popularity_order, k=20, method='hybrid', item_index=None):
    """Rank positive unseen scores desc/code asc; fill zeros using popularity."""
    if not isinstance(k,(int,np.integer)) or k<=0:raise ValueError('k must be positive')
    codes=np.asarray(codes,dtype=str);s=np.asarray(scores,dtype=float).ravel();m=np.asarray(available,dtype=bool)
    if s.shape!=codes.shape or m.shape!=codes.shape or not np.isfinite(s).all() or (s<0).any():raise ValueError('Invalid aligned ranking vectors')
    ix=item_index if item_index is not None else {i:j for j,i in enumerate(codes)}
    if len(ix)!=len(codes) or len(popularity_order)!=len(codes):raise ValueError('Invalid catalog')
    candidates=np.flatnonzero(m & (s>0))
    ordered=candidates[np.lexsort((codes[candidates],-s[candidates]))][:k]
    out=[(str(codes[j]),float(s[j]),method) for j in ordered];used={i for i,_,_ in out}
    if len(out)<k:
        for i in popularity_order:
            i=str(i);j=ix[i]
            if m[j] and i not in used:
                out.append((i,float(s[j]),'popularity_fallback'));used.add(i)
                if len(out)==k:break
    return out

def recommend_hybrid(codes, content_scores, collaborative_scores, selected, popularity_order, content_weight, k=10, item_index=None):
    m=unseen_mask(codes,selected)
    s=blend_scores(content_scores,collaborative_scores,m,content_weight)
    return rank_scores(codes,s,m,popularity_order,k,'hybrid',item_index)
