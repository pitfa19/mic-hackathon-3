"""2.8: measure the lattice from the image. The c2db STEM images share one pixel size (a fixed ~12.8 A field of view
on 256 px, checked in the README), so a query's lattice relative to a retrieved template is the shift between their
radial power spectra on a log-q axis. a_pred = a_template * q_template / q_query, applied to a and b (c kept).
Applied to the fusion and ranker template choices from dev_predict.py (same template, same species; only a, b change).
Reads dev `image` only. Run: python scale_fix.py -> dev_predictions_scaled.json; then python dev_score.py dev_predictions_scaled.json"""
import io, json
from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image
HERE = Path(__file__).resolve().parent
TRAIN = HERE.parent / "ext" / "c2db-stem" / "train.parquet"
N = 256; LQ = np.linspace(np.log(4 / N), np.log(0.45), 400)       # log spatial frequency grid (cycles/px)
fy, fx = np.meshgrid(np.fft.fftfreq(N), np.fft.fftfreq(N), indexing="ij"); Q = np.log(np.maximum(np.hypot(fx, fy), 1e-9))
WIN = np.outer(np.hanning(N), np.hanning(N))


def logspec(b):
    im = np.asarray(Image.open(io.BytesIO(b["bytes"])).convert("L"), float); im = (im - im.mean()) * WIN
    P = np.abs(np.fft.fft2(im)) ** 2
    h, _ = np.histogram(Q, bins=np.r_[LQ, LQ[-1] + LQ[1] - LQ[0]], weights=P); c, _ = np.histogram(Q, bins=np.r_[LQ, LQ[-1] + LQ[1] - LQ[0]])
    s = np.log1p(h / np.maximum(c, 1)); s = s - np.convolve(s, np.ones(41) / 41, "same")     # remove the smooth background
    return (s - s.mean()) / (s.std() + 1e-9)


def ratio(sq, st, max_shift=0.25):
    """q_template / q_query from the best log-q shift (|ln ratio| <= max_shift), parabolic refinement"""
    step = LQ[1] - LQ[0]; K = int(max_shift / step); best = None
    sh = np.arange(-K, K + 1); cc = np.array([np.dot(np.roll(sq, k)[K:-K], st[K:-K]) for k in sh])
    i = int(cc.argmax()); d = 0.0
    if 0 < i < len(cc) - 1:
        den = cc[i - 1] - 2 * cc[i] + cc[i + 1]; d = 0.5 * (cc[i - 1] - cc[i + 1]) / den if den < 0 else 0.0
    return float(np.exp((sh[i] + d) * step)), float(cc.max() / len(sq))


if __name__ == "__main__":
    split = json.load(open(HERE / "dev_split.json")); dev_ids = set(split["dev_ids"])
    d = pd.read_parquet(TRAIN, columns=["id", "question", "image"])
    spec = {k: logspec(b) for k, b in zip(d.id, d.image)}
    gal = pd.read_parquet(TRAIN, columns=["id", "answer"]); gal = gal[~gal.id.isin(dev_ids)]
    # identify each prediction's template by its unscaled lattice + species pattern is fragile, so re-derive the template
    # choice: dev_predict stores the template cell; match it back to the gallery cell (a, b, c, angles) exactly
    from p8_stem_ref import structure
    cells = {tuple(np.round(structure(a)[0], 4)): k for k, a in zip(gal.id, gal.answer)}
    P = json.load(open(HERE / "dev_predictions.json")); out = {}
    # validation on train only: leave-one-out nearest template by spectrum among same-formula-pattern rows
    for name in ("fusion", "ranker"):
        out[name + "+scale"] = {}
        for k, p in P[name].items():
            if p is None: out[name + "+scale"][k] = None; continue
            cell = np.array(p[0])
            tk = cells.get(tuple(np.round(cell, 4)))
            if tk is None and name == "ranker":                       # ranker rescaled a,b; fall back to fusion's template
                tk = cells.get(tuple(np.round(np.array(P["fusion"][k][0]), 4))) if P["fusion"][k] else None
                if tk is not None: cell = np.array(P["fusion"][k][0]); p = P["fusion"][k][:1] + p[1:]
            if tk is None: out[name + "+scale"][k] = p; continue
            r, _ = ratio(spec[k], spec[tk])
            c2 = cell.copy(); c2[:2] *= r
            out[name + "+scale"][k] = [c2.tolist(), p[1], p[2]]
    out.update(P)
    json.dump(out, open(HERE / "dev_predictions_scaled.json", "w"))
    print("wrote", {k: len(v) for k, v in out.items()})
