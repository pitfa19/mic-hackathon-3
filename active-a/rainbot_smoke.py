import numpy as np
from skimage.color import rgb2lab, deltaE_ciede2000
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import Matern

rng = np.random.default_rng(42)
def de(a,b):
    return deltaE_ciede2000(rgb2lab(np.clip(a,0,1)),rgb2lab(np.clip(b,0,1)))
ref = np.array([[.25,.62,.20],[.10,.35,.48],[.85,.42,.12]])[:,None,None,:]
gain = 1+.15*np.sin(np.linspace(0,6,40)[None,:,None,None]+np.arange(3))
raw = ref*gain+rng.normal(0,.004,(3,40,24,3))
corrected = raw[:,:,1:]*ref/raw[:,:,:1]
print(f"calibration mean_DE00 raw={de(raw[:,:,1:],ref).mean():.3f} corrected={de(corrected,ref).mean():.3f}")

def mix(x):
    return .9*np.exp(-x @ np.array([[2,.2,.1],[.1,2,.4],[.2,.1,2]]))
grid = np.array([x for x in np.ndindex(11,11,11) if sum(x)<=10])/10
target = mix(np.array([.24,.42,.16]))
idx, losses = [], []
gp = GaussianProcessRegressor(kernel=Matern(.35,nu=2.5),optimizer=None,normalize_y=True,alpha=.001)
for i in range(24):
    if i < 4:
        j = [0,10,65,len(grid)-1][i]
    else:
        mu,sd = gp.fit(grid[idx],losses).predict(grid,return_std=True)
        score = mu-1.6*sd
        score[idx] = np.inf
        j = score.argmin()
    light = gain[0,i,0]
    white = .8*light+rng.normal(0,.002,3)
    measured = mix(grid[j])*light+rng.normal(0,.002,3)
    idx.append(j)
    losses.append(float(de(measured*.8/white,target)))
best = np.argmin(losses)
print(f"synthetic trials={len(idx)} best_trial={best+1} dyes={grid[idx[best]]} best_measured_DE00={losses[best]:.3f} noiseless_DE00={de(mix(grid[idx[best]]),target):.3f}")
