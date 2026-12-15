import numpy as np
from scipy.signal import lfilter

rng = np.random.default_rng(42)
x = np.linspace(0,1,256)
def surface():
    return (np.sin(14*x+rng.uniform(0,6))>0).astype(float)+.08*np.sin(78*x+rng.uniform(0,6))
def scan(h,g):
    z = lfilter([g],[1,g-1],h,zi=[(1-g)*h[0]])[0]
    force = np.maximum(0,h-np.r_[h[0],z[:-1]])
    return np.sqrt(np.mean((z-h)**2)), force.max()
train = [surface() for _ in range(8)]
test = [surface() for _ in range(16)]
def evaluate(batch,g):
    e,f = np.array([scan(h,g) for h in batch]).T
    return e.mean(),f.max()
cap = 1.02
_,gain = min((e,g) for g in np.arange(.1,1.9,.05)
             for e,f in [evaluate(train,g)] if f<=cap)
e,f = evaluate(test,gain)
print(f"synthetic heldout_lines={len(test)} initial_gain=0.25 initial_RMSE={evaluate(test,.25)[0]:.5f} tuned_gain={gain:.2f} tuned_RMSE={e:.5f} peak_force_proxy={f:.5f} cap={cap}")
