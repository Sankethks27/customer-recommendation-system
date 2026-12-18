"""Load a trusted, previously fitted recommendation bundle for selected-item profiles.

No customer history or test data is loaded. The runtime does not deserialize
the fitted TF-IDF vectorizer; inference uses the stored sparse item features.
The caller must trust the metadata provenance and supply only permitted files.
"""
from pathlib import Path
import json, hashlib
import numpy as np
import pandas as pd
from scipy import sparse
from . import content_recommender as cb
from . import collaborative_recommender as cf
from . import hybrid_recommender as hy

def _sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

class FinalRecommender:
    def __init__(self, model_dir):
        directory=Path(model_dir)
        self.metadata=json.loads((directory/'final_model_metadata.json').read_text(encoding='utf-8'))
        m=self.metadata
        if m.get('test_used_for_fit') is not False or m.get('fit_partition')!='train + validation':
            raise ValueError('Invalid historical fit metadata')
        self.recipe=m['selected_recipe'];self.family=self.recipe['family']
        if self.family not in {'popularity','content','collaborative','hybrid'}:raise ValueError('Unknown model family')
        required={'final_catalog.parquet','final_popularity_ranking.parquet'}
        if self.family in ('content','hybrid'):required|={'final_tfidf_vectorizer.joblib','final_item_tfidf_matrix.npz'}
        if self.family in ('collaborative','hybrid'):required.add('final_item_neighbor_graph.npz')
        manifest={a['filename']:a for a in m['model_files']}
        if set(manifest)!=required or len(manifest)!=len(m['model_files']):raise ValueError('Unexpected model file manifest')
        for name,a in manifest.items():
            p=directory/name
            if not p.is_file() or _sha(p)!=a['sha256']:raise ValueError('Model file integrity check failed: '+name)
        self.catalog=pd.read_parquet(directory/'final_catalog.parquet',engine='pyarrow')
        if list(self.catalog.columns)!=['row_index','stock_code','description','distinct_customers','purchase_line_count']:
            raise ValueError('Unexpected catalog schema')
        self.codes=self.catalog.stock_code.astype(str).tolist();n=len(self.codes)
        if not n or len(set(self.codes))!=n or self.codes!=sorted(self.codes) or self.catalog.row_index.tolist()!=list(range(n)):
            raise ValueError('Catalog alignment failed')
        if n!=m['historical_catalog_items']:raise ValueError('Catalog count differs from metadata')
        self.index={i:j for j,i in enumerate(self.codes)}
        rank=pd.read_parquet(directory/'final_popularity_ranking.parquet',engine='pyarrow')
        self.popularity=rank.stock_code.astype(str).tolist()
        if len(self.popularity)!=n or set(self.popularity)!=set(self.codes) or rank['rank'].tolist()!=list(range(1,n+1)):
            raise ValueError('Popularity ranking alignment failed')
        expected=rank.assign(stock_code=rank.stock_code.astype(str)).sort_values(['distinct_customers','stock_code'],ascending=[False,True])
        if expected.stock_code.tolist()!=self.popularity:raise ValueError('Popularity order invalid')
        if dict(zip(self.codes,self.catalog.distinct_customers))!=dict(zip(self.popularity,rank.distinct_customers)):raise ValueError('Popularity counts disagree with catalog')
        self.item_matrix=None;self.graph=None
        if self.family in ('content','hybrid'):
            self.item_matrix=sparse.load_npz(directory/'final_item_tfidf_matrix.npz').tocsr()
            if self.item_matrix.shape[0]!=n or self.item_matrix.shape[1]!=m['tfidf_features'] or not np.isfinite(self.item_matrix.data).all() or (self.item_matrix.data<0).any():
                raise ValueError('Invalid TF-IDF matrix')
        if self.family in ('collaborative','hybrid'):
            self.graph=sparse.load_npz(directory/'final_item_neighbor_graph.npz').tocsr()
            if self.graph.shape!=(n,n) or not np.isfinite(self.graph.data).all() or (self.graph.data<=0).any() or (self.graph.data>1).any() or np.any(self.graph.diagonal()!=0) or np.any(np.diff(self.graph.indptr)>self.recipe['cf_config']['max_neighbors']):
                raise ValueError('Invalid graph')
    def recommend(self, selected_items=(), k=10):
        """Return (product code, ranking score, method); no real customer ID."""
        if not isinstance(k,(int,np.integer)) or k<=0:raise ValueError('k must be a positive integer')
        seen=set(map(str,selected_items))
        if not seen<=set(self.index):raise ValueError('Selected items must belong to the historical catalog')
        if self.family=='popularity':
            return hy.rank_scores(self.codes,np.zeros(len(self.codes)),hy.unseen_mask(self.codes,seen),self.popularity,k,'popularity',self.index)
        if self.family=='content':
            return cb.recommend_content(self.codes,self.item_matrix,self.index,seen,self.popularity,k)
        if self.family=='collaborative':
            return cf.recommend_collaborative(self.codes,self.graph,self.index,seen,self.popularity,k)
        a=cb.cosine_scores(self.item_matrix,cb.build_profile(self.item_matrix,self.index,seen))
        b=cf.collaborative_scores(self.graph,self.index,seen)
        return hy.recommend_hybrid(self.codes,a,b,seen,self.popularity,self.recipe['content_weight'],k,self.index)
