"""1.3 scout S4 feasibility probe (not a logged result). Run from llm-ml/: ../.venv-shared/bin/python t13_s4_probe.py
1) GPT position bias, 2) gpt_0 vs gpt_1 agreement on identical candidate sets, 3) baseline vs +16 descriptors
(descriptor list of arXiv:2611.29814), same clogit and 5-fold CV as t13_baseline.py, seeds 0 and 1. ~3 min."""
import numpy as np
from scipy import ndimage as ndi
from scipy.stats import chisquare, binom, skew, kurtosis
src = open('t13_baseline.py').read(); exec(src[:src.index("print(f\"{'trace'")])  # T, build, cv, fit_clogit

def desc16(p):
    a = np.asarray(p, float); z = (a - a.mean()) / (a.std() + 1e-9)
    gx, gy = ndi.sobel(z, 1) / 8, ndi.sobel(z, 0) / 8; g = np.hypot(gx, gy)
    F = np.abs(np.fft.fftshift(np.fft.fft2(z))) ** 2
    f = np.hypot(*np.meshgrid(np.fft.fftshift(np.fft.fftfreq(a.shape[1])), np.fft.fftshift(np.fft.fftfreq(a.shape[0]))))
    h = np.histogram(z, 32, (-4, 4))[0]; q = h[h > 0] / h.sum(); p05, p95 = np.percentile(a, [5, 95])
    return [a.mean(), a.std(), p05, p95, p95 - p05, skew(a.ravel()), kurtosis(a.ravel()), g.mean(), g.std(), (g ** 2).mean(),
            np.abs(ndi.laplace(z)).mean(), -(q * np.log(q)).sum() / np.log(32), F[f > 0.25].sum() / (F.sum() + 1e-9),
            np.abs(gx).mean() - np.abs(gy).mean(), (z[:, :-1] * z[:, 1:]).mean(), (z[:-1] * z[1:]).mean()]

NAMES += [f'd16_{i}' for i in range(16)]
D = {k: build(tr)[:2] for k, tr in T.items()}
gy = np.concatenate([D[k][1] for k in D if k.startswith('gpt')]); c = np.bincount(gy, minlength=20)
print('GPT pick-index counts', c.tolist(), f'chi2 p={chisquare(c).pvalue:.4f}')
same = (D['gpt_decision_trace_0'][1] == D['gpt_decision_trace_1'][1]).sum()
print(f'gpt_0 vs gpt_1 same pick on identical candidates: {same}/100; P(<= {same} | any history-free policy, p>=0.05) <= {binom.cdf(same, 100, 0.05):.3f}')
res = []
for k, tr in T.items():
    X, y = D[k]
    F = np.array([[desc16(p) for p in np.asarray(tr[s]['patches'])] for s in sorted(tr)])
    r = [np.mean([cv(Z, y, seed=s)[0] for s in (0, 1)]) for Z in (X, np.concatenate([X, F], 2))]
    res.append((k, r)); print(f'{k:28s} baseline {r[0]:.1%}   +16 descriptors {r[1]:.1%}')
for g in ('gpt', 'sim'):
    print(f'MEAN {g}: ' + '  '.join(f'{np.mean([r[i] for k, r in res if k.startswith(g)]):.1%}' for i in range(2)))
