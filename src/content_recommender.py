"""Historical content features and deterministic ranking for implicit-feedback recommendations."""
import numpy as np
from scipy import sparse
from sklearn.feature_extraction.text import TfidfVectorizer
DEFAULT_CONFIG = dict(lowercase=True, strip_accents='unicode', stop_words='english',
    ngram_range=(1,2), min_df=1, max_df=1.0, max_features=15000,
    sublinear_tf=True, norm='l2', smooth_idf=True)

def fit_content_catalog(descriptions, config=None):
    """Fit one sparse TF-IDF row per historical product in canonical order."""
    cfg=dict(DEFAULT_CONFIG)
    if config:cfg.update(config)
    vectorizer=TfidfVectorizer(**cfg,dtype=np.float64)
    docs=list(descriptions)
    if not docs:raise ValueError('Empty historical catalog')
    # All-empty vocabulary is an explicit fit error; individual blank rows are zero.
    matrix=vectorizer.fit_transform(docs).tocsr()
    matrix.sort_indices()
    return vectorizer,matrix

def build_profile(item_matrix, item_index, selected_items):
    """L2-normalized sum, each distinct historically selected product contributes once."""
    selected=sorted(set(map(str,selected_items)))
    indices=[item_index[i] for i in selected if i in item_index]
    if not indices:return sparse.csr_matrix((1,item_matrix.shape[1]),dtype=np.float64)
    profile=sparse.csr_matrix(item_matrix[indices].sum(axis=0),dtype=np.float64)
    length=float(np.sqrt(profile.multiply(profile).sum()))
    if length>0:profile=profile.multiply(1/length).tocsr()
    profile.eliminate_zeros()
    return profile

def cosine_scores(item_matrix, profile):
    """Only materialize one length-items score vector per user; never dense user-item matrix."""
    out=(item_matrix @ profile.T).toarray().ravel()
    if not np.isfinite(out).all():raise ValueError('Nonfinite similarity')
    return np.clip(out,0.0,1.0)

def recommend_content(codes, item_matrix, item_index, selected_items, popularity_order, k=10):
    """Positive cosine desc/code asc; fill zero-score slots using historical popularity."""
    if not isinstance(k,(int,np.integer)) or k<=0:raise ValueError('k must be positive')
    codes=np.asarray(codes,dtype=str)
    if len(codes)!=item_matrix.shape[0] or len(item_index)!=len(codes) or len(popularity_order)!=len(codes):
        raise ValueError('Misaligned catalog')
    seen=set(map(str,selected_items));profile=build_profile(item_matrix,item_index,seen)
    scores=cosine_scores(item_matrix,profile)
    positive=np.flatnonzero((scores>0)&~np.isin(codes,list(seen)))
    ordered=positive[np.lexsort((codes[positive],-scores[positive]))]
    result=[(str(codes[i]),float(scores[i]),'content') for i in ordered[:k]]
    used=seen|{i for i,_,_ in result}
    if len(result)<k:
        for i in popularity_order:
            i=str(i)
            if i not in used:
                result.append((i,float(scores[item_index[i]]),'popularity_fallback'))
                used.add(i)
                if len(result)==k:break
    return result
