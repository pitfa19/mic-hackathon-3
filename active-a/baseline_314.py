"""3.14 smallest honest baseline on mexpsimu bundled hyperspectral data.

Part 1 (real data, NO labels exist): PCA reconstruction error + IsolationForest outliers,
        then a spatial-coherence rule (clustered -> candidate novelty, isolated -> candidate artifact).
Part 2 (SYNTHETIC INJECTION, labels are ours): inject isolated spike artifacts and a coherent
        patch of altered spectra, measure detection recall and the coherence rule's accuracy.
"""
import time
import numpy as np
import mexpsimu
from scipy.ndimage import convolve
from sklearn.decomposition import PCA
from sklearn.ensemble import IsolationForest

K8 = np.ones((3, 3)); K8[1, 1] = 0
NCOMP, FRAC = 5, 0.02  # PCA components, flagged fraction


def standardise(spec):
    x = spec.reshape(-1, spec.shape[-1]).astype(float)
    return (x - x.mean(0)) / (x.std(0) + 1e-12)


def pca_error(x):
    p = PCA(NCOMP, random_state=0).fit(x)
    return ((x - p.inverse_transform(p.transform(x))) ** 2).mean(1)


def flag_top(score, frac=FRAC):
    return score >= np.quantile(score, 1 - frac)


def coherence(mask2d):
    """number of flagged 8-neighbours for each pixel"""
    return convolve(mask2d.astype(int), K8, mode="constant")


def real(name):
    ds = mexpsimu.ScanDataset.from_preset(name) if hasattr(mexpsimu.ScanDataset, "from_preset") else None
    scope = mexpsimu.Microscope(name)
    spec = scope.dataset.spectra if hasattr(scope, "dataset") else None
    return scope, spec


def load(name):
    import os
    d = np.load(os.path.join(os.path.dirname(mexpsimu.__file__), "data", name + ".npz"))
    return d["spectra"], d["vstep"]


print("=== Part 1: real bundled data, no novelty/artifact labels in any .npz (keys: image, image2, spectra, vstep)")
for name in ["PTO_BEPS_1d3um", "PTO_BEPS_1d7um", "PTO_BEPS_3um", "artificial_defect_cAFM"]:
    spec, v = load(name)
    h, w, n = spec.shape
    t = time.perf_counter()
    x = standardise(spec)
    err = pca_error(x)
    m_pca = flag_top(err).reshape(h, w)
    iso = IsolationForest(n_estimators=200, contamination=FRAC, random_state=0).fit(x)
    m_iso = (iso.predict(x) == -1).reshape(h, w)
    dt = time.perf_counter() - t
    nb = coherence(m_pca)
    clustered = int((m_pca & (nb >= 2)).sum()); isolated = int((m_pca & (nb == 0)).sum())
    overlap = int((m_pca & m_iso).sum())
    rr, cc = np.nonzero(m_pca & (nb >= 2))
    bbox = (int(rr.min()), int(rr.max()), int(cc.min()), int(cc.max())) if len(rr) else None
    print(f"{name}: spectra {spec.shape}, vstep {v.shape}; PCA{NCOMP} flagged {int(m_pca.sum())} px "
          f"(top {FRAC:.0%}); clustered(>=2 nb) {clustered}, isolated(0 nb) {isolated}, "
          f"other {int(m_pca.sum())-clustered-isolated}; IsoForest flagged {int(m_iso.sum())}, "
          f"overlap with PCA {overlap}; clustered bbox rows/cols {bbox}; {dt:.2f} s")

print("\n=== Part 2: SYNTHETIC INJECTION on PTO_BEPS_1d7um (labels injected by us, not from organisers)")
spec0, v = load("PTO_BEPS_1d7um")
h, w, n = spec0.shape
amp = spec0.std()
def trial(seed, s):
        rng = np.random.default_rng(seed)
        spec = spec0.copy()
        label = np.zeros((h, w), int)  # 1 = artifact, 2 = novelty
        # novelty: 6x6 coherent patch, loop scaled 0.3x plus smooth offset (changed physics, spatially coherent)
        r0, c0 = rng.integers(5, h - 11), rng.integers(5, w - 11)
        spec[r0:r0 + 6, c0:c0 + 6] = (1 - 0.7 * s) * spec[r0:r0 + 6, c0:c0 + 6] + 1.5 * s * amp * np.sin(np.linspace(0, 3 * np.pi, n))
        label[r0:r0 + 6, c0:c0 + 6] = 2
        # artifacts: 36 isolated pixels, glitch spike on 3 random steps or a white-noise burst
        free = np.argwhere(label == 0)
        for r, c in free[rng.choice(len(free), 36, replace=False)]:
            if rng.random() < 0.5:
                spec[r, c, rng.choice(n, 3, replace=False)] += rng.choice([-1, 1]) * 12 * s * amp
            else:
                spec[r, c] += rng.normal(0, 3 * s * amp, n)
            label[r, c] = 1
        x = standardise(spec)
        flagged = flag_top(pca_error(x), 72 / (h * w)).reshape(h, w)  # budget = number injected
        nb = coherence(flagged)
        pred = np.where(nb >= 2, 2, 1)  # rule: clustered -> novelty, else artifact
        inj = label > 0
        det = flagged & inj
        return dict(
            recall=det.sum() / inj.sum(), precision=det.sum() / flagged.sum(),
            rec_art=(flagged & (label == 1)).sum() / (label == 1).sum(),
            rec_nov=(flagged & (label == 2)).sum() / (label == 2).sum(),
            rule_acc=(pred[det] == label[det]).mean() if det.sum() else np.nan,
            end2end=((pred == label) & det).sum() / inj.sum())

for s in (1.0, 0.5, 0.25, 0.1):
    rows = [trial(seed, s) for seed in range(10)]
    print(f"injection strength s={s}: " + "  ".join(
        f"{k} {np.nanmean([r[k] for r in rows]):.3f}" for k in rows[0]) + "  (mean of 10 seeds)")
print("s scales how far injected spectra deviate (s=1: spikes 12 sigma, noise 3 sigma, patch loop x0.3 + 1.5 sigma sine).")
print("recall/precision: PCA-error detector vs injected pixels; rec_art/rec_nov: recall per class;")
print("rule_acc: novelty-vs-artifact accuracy of the coherence rule on detected injected pixels;")
print("end2end: fraction of all injected pixels both detected and correctly typed.")
