"""Unsupervised well fingerprint repeatability, without condition labels."""
from pathlib import Path
import time
import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist
from sklearn.cluster import MiniBatchKMeans
from threadpoolctl import threadpool_limits

t0 = time.perf_counter()
path = Path(__file__).parent / "virus_data/SARS2_surface_dynamics_hackathon/tables/tracks_all.parquet"
cols = ["frac_"+s for s in ("confined", "directed", "free", "immobile", "unclassified")]
df = pd.read_parquet(path, columns=["qc_pass","movie_id","well_id",*cols])
df = df.loc[df.qc_pass].dropna(subset=cols)
x = df[cols].to_numpy(float)
movies = df.groupby(["well_id","movie_id"],sort=True).indices
wells = sorted(df.well_id.unique())
groups = [np.array([j for j,(w,m) in enumerate(movies) if w == well]) for well in wells]
print("tracks movies wells chance",len(x),len(movies),len(wells),1/len(wells))
def pool(z):
    return np.stack([z[idx].mean(axis=0) for idx in movies.values()])

def score(z, left, right):
    a, b = [np.stack([z[g].mean(axis=0) for g in half]) for half in (left,right)]
    # Fractional credit for ties. A constant descriptor earns chance.
    d = cdist(a,b)
    ties = np.isclose(d,d.min(axis=1,keepdims=True),rtol=0,atol=1e-12)
    return (ties.diagonal()/ties.sum(axis=1)).mean()

rng = np.random.default_rng(17)
baseline = pool(x)
scores = []
with threadpool_limits(limits=1):
    for rep in range(50):
        halves = [np.array_split(rng.permutation(g),2) for g in groups]
        left, right = zip(*halves)
        fit_ids = np.concatenate([list(movies.values())[i] for i in np.concatenate(left)])
        km = MiniBatchKMeans(n_clusters=12, n_init=3, random_state=17, batch_size=1024)
        km.fit(x[fit_ids])
        hist = pool(np.eye(km.n_clusters)[km.predict(x)])
        scores.append([score(z,left,right) for z in (baseline,hist)])
scores = np.array(scores)
print("occupancy and cluster top1",scores.mean(0),"delta",np.diff(scores,axis=1).mean())
print("10/90 split percentiles",np.percentile(scores,[10,90],axis=0))
print("seconds",time.perf_counter()-t0)
