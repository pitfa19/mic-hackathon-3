"""Synthetic tests only. Distances and speeds in arbitrary units."""
import numpy as np
from scipy.spatial import Delaunay

x = np.arange(512)
surface = np.sin(x/16) + .25*np.cos(x/4)
for speed in (1, 2, 4, 8):
    z = surface[0]
    trace = []
    for h in surface:
        z += (1-np.exp(-1/speed))*(h-z)
        trace.append(z)
    print(f"3.15 speed={speed} time={len(x)/speed:g} tracking_RMSE={np.mean((trace-surface)**2)**.5:.6f}")

rng = np.random.default_rng(42)
truth = rng.uniform(-12,12,(100,2))
guess = np.zeros_like(truth)
contacts = 0
for step in (8,4,2,1):
    probe = guess[:,None,:] + step*np.mgrid[-1:2,-1:2].reshape(2,-1).T
    signal = np.exp(-np.sum((probe-truth[:,None,:])**2,axis=2)/72) + rng.normal(0,.002,probe.shape[:2])
    guess = probe[np.arange(len(truth)),signal.argmax(1)]
    contacts += probe.shape[1]
err = np.linalg.norm(guess-truth,axis=1)
print(f"3.16 trials={len(err)} contacts/trial={contacts} mean_error={err.mean():.5f} p95={np.percentile(err,95):.5f} within_1={np.mean(err<=1):.2%}")

# Vertical wall x=f(y,z). Pick the triangle centre farthest from existing probes.
yz = rng.random((300,2))
xyz = np.column_stack((.08*np.sin(6*yz[:,0])*np.cos(5*yz[:,1]),yz))
faces = Delaunay(yz).simplices
centres = xyz[faces].mean(1)
gap = np.linalg.norm(centres[:,None,:]-xyz,axis=2).min(1)
p = centres[gap.argmax()]
print(f"3.17 points={len(xyz)} triangles={len(faces)} next_xyz={p.round(6)} nearest_gap={gap.max():.6f} wall_error={abs(p[0]-.08*np.sin(6*p[1])*np.cos(5*p[2])):.6f}")
