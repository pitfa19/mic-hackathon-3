"""Learn to rank training templates, mirror the baseline FFT and score positions locally."""
from collections import Counter
import io
import math
from pathlib import Path
import re
import time
import numpy as np
import pandas as pd
from ase.data import atomic_numbers
from ase.geometry import cellpar_to_cell
from PIL import Image
from scipy.optimize import linear_sum_assignment
from threadpoolctl import threadpool_limits
from sklearn.ensemble import ExtraTreesRegressor

ROOT = Path(__file__).parent / "hf"


def composition(counts):
    g = math.gcd(*counts.values())
    return sorted((n//g, atomic_numbers[s], s) for s,n in counts.items())


def formula(question):
    f = re.search(r"chemical formula is (\S+)\.", question)[1]
    return composition({s:int(n or 1) for s,n in re.findall(r"([A-Z][a-z]?)(\d*)", f)})


def structure(answer):
    lines = answer.strip().split(". The miller")[0].splitlines()
    cell = np.fromstring(" ".join(lines[:2]),sep=" ")
    atoms = [row.split() for row in lines[2:]]
    return cell, [a[0] for a in atoms], np.array([a[1:4] for a in atoms],float)


def features(data):
    pixels = np.array([np.asarray(Image.open(io.BytesIO(b["bytes"])).convert("L").resize((32,32)),
                                  np.float32)/255 for b in data.image])
    fft = np.log1p(np.abs(np.fft.fftshift(np.fft.fft2(pixels),axes=(1,2))))
    def unit(v):
        v = v.reshape(len(data),-1)
        v = v-v.mean(1,keepdims=True)
        return v/np.maximum(np.linalg.norm(v,axis=1,keepdims=True),1e-8)
    chem = np.zeros((len(data),119))
    for row,comp in zip(chem,data.question.map(formula)):
        for count,z,_ in comp:
            row[z] = count
    return (unit(pixels),unit(fft),fft.reshape(len(data),-1),chem/chem.sum(1,keepdims=True))


def distance(x,y):
    # Euclidean distances via matrix multiplication, with float64 accumulation.
    x = x.astype(float,copy=False)
    y = y.astype(float,copy=False)
    d2 = -2 * (x @ y.T)
    d2 += np.einsum("ij,ij->i",x,x)[:,None]
    d2 += np.einsum("ij,ij->i",y,y)
    return np.sqrt(np.maximum(d2,0))


def candidates(query, gallery, offset=None):
    distances = [distance(x,y) for x,y in zip(query,gallery)]
    if offset is not None:
        for d in distances:
            np.fill_diagonal(d[:,offset:],np.inf)
    # Both image domains have unit norm. Include the original FFT neighbour.
    fusion = distances[0]+distances[1]
    idx = np.c_[np.argsort(fusion,axis=1)[:,:12],distances[2].argmin(1)]
    ds = [np.take_along_axis(d,idx,axis=1) for d in distances]
    for d in ds[:3]:
        ds.append(d/(d.min(1,keepdims=True)+1.e-6))
    return idx, np.stack(ds,axis=-1), fusion


def substitute(template, target):
    cell, atoms, frac = template
    source = composition(Counter(atoms))
    if [v[0] for v in source] != [v[0] for v in target]:
        return None
    # Prefer retaining a shared element, then similar atomic numbers within equal counts.
    cost = [[1.e6*(n!=m)+100*(s!=t)+abs(z-w) for m,w,t in target] for n,z,s in source]
    rows,cols = linear_sum_assignment(cost)
    mapping = {source[i][2]:target[j][2] for i,j in zip(rows,cols)}
    return cell, [mapping[s] for s in atoms], frac


def rmsd(pred, truth):
    # Species-constrained periodic assignment after translation. No rescaling to true lengths.
    if pred is None or Counter(pred[1]) != Counter(truth[1]):
        return np.nan
    pred_cell, a, x = pred
    true_cell, b, y = truth
    cell = cellpar_to_cell(true_cell)
    x = x @ cellpar_to_cell(pred_cell) @ np.linalg.inv(cell)
    mismatched = np.not_equal.outer(a,b)
    anchor = min(range(len(a)),key=lambda i:a.count(a[i]))
    images = np.indices((3,3,3)).reshape(3,-1).T-1
    best = np.inf
    for j in np.flatnonzero(~mismatched[anchor]):
        shift = y[j]-x[anchor]
        for _ in range(5):
            frac = x[:,None,:]+shift-y
            candidates = (frac[:,:,None,:]-np.rint(frac)[:,:,None,:]+images) @ cell
            cost = (candidates**2).sum(-1)
            rows,cols = linear_sum_assignment(np.where(mismatched,np.inf,cost.min(-1)))
            diff = candidates[rows,cols,cost[rows,cols].argmin(1)]
            best = min(best, np.sqrt(np.mean((diff**2).sum(1))))
            delta = diff.mean(0) @ np.linalg.inv(cell)
            if np.linalg.norm(delta)<1.e-9:
                break
            shift -= delta
    return best


def main():
    tic = time.perf_counter()
    train = pd.read_parquet(ROOT/"train.parquet",columns=["question","answer","image"])
    gallery = features(train)
    templates = list(train.answer.map(structure))
    train_a = np.array([s[0][0] for s in templates])
    def batch(start):
        idx, pairs, _ = candidates([v[start:start+128] for v in gallery],gallery,start)
        assert not (idx == np.arange(start,start+len(idx))[:,None]).any()
        return idx,pairs
    with threadpool_limits(limits=2):
        batches = [batch(i) for i in range(0,len(train),128)]
    idx, pairs = map(np.concatenate,zip(*batches))
    print("training pairs ready",len(idx),time.perf_counter()-tic,flush=True)
    y = np.abs(train_a[:,None]-train_a[idx])
    ranker = ExtraTreesRegressor(n_estimators=96, min_samples_leaf=6, n_jobs=3, random_state=17)
    ranker.fit(pairs.reshape(y.size,-1), np.log1p(y).ravel())
    test = pd.read_parquet(ROOT/"test.parquet",columns=["question","image"])
    idx, pairs, fusion = candidates(features(test),gallery)
    loss = ranker.predict(pairs.reshape(idx.size,-1)).reshape(idx.shape)
    chosen = idx[np.arange(len(idx)),loss.argmin(1)]
    predictions = {"FFT":[], "fusion":[], "ranker":[]}
    train_forms = list(train.question.map(formula))
    def signature(comp):
        return tuple(v[0] for v in comp)
    for i,comp in enumerate(test.question.map(formula)):
        predictions["FFT"].append(templates[idx[i,-1]])
        compatible = next(j for j in fusion[i].argsort() if signature(comp)==signature(train_forms[j]))
        predictions["fusion"].append(substitute(templates[compatible],comp))
        pick = next((idx[i,k] for k in loss[i].argsort()
                     if signature(comp)==signature(train_forms[idx[i,k]])),compatible)
        cell, species, frac = substitute(templates[pick],comp)
        cell = cell.copy()
        cell[:2] *= train_a[chosen[i]]/cell[0]
        predictions["ranker"].append((cell,species,frac))
    # Labels enter only after freezing all predictions.
    truth = list(pd.read_parquet(ROOT/"test.parquet",columns=["answer"]).answer.map(structure))
    for name,pred in predictions.items():
        mae = np.mean([abs(s[0][0]-t[0][0]) for s,t in zip(pred,truth,strict=True)])
        err = np.array([rmsd(s,t) for s,t in zip(pred,truth)])
        valid = err[np.isfinite(err)]
        print(name, "MAE",mae, "comparable",len(valid), "of",len(err),
              "mean conditional RMSD",valid.mean() if len(valid) else None,
              "median",np.median(valid) if len(valid) else None,
              "under 0.1",np.sum(err<.1),"out of all",len(err))
    print("seconds",time.perf_counter()-tic)


if __name__ == "__main__":
    main()
