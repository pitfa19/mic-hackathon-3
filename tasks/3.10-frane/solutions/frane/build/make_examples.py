"""Example scans for the figures: the FIRST scans of the robustness sample (no picking), with their alarm traces.

  damaged scan 1 of the sample (fracture): onset in one line, spread over 10 lines, spread over 50 lines
  clean scan 0 of the sample: untouched, and with one 2 nm glitch line

Images are our own simulator runs (organisers' simulator code, seeds 970001 and 973000). No organiser image is used.

    python3 build/make_examples.py --swarm DIR
"""
import argparse
from pathlib import Path

import numpy as np

import make_robustness as R


def small(tr, rt):
    """Mean of the channels, each line minus its median, 2x2 block mean, float16."""
    m = 0.5 * (tr.astype(np.float64) + rt)
    m -= np.median(m, axis=1, keepdims=True)
    return m.reshape(512, 2, 512, 2).mean(axis=(1, 3)).astype(np.float16)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--swarm", required=True)
    a = ap.parse_args()
    R.setup(a.swarm)
    g = R._G
    out = {}
    i = 1                                                    # first fracture scan of the sample
    cls, (k, pitch), seed = 1 + i % 4, R.design(i // 4), R.SEED0 + i
    S = R.surface(g["SURFACE_KINDS"][k], seed, pitch)
    cln, dam, onset = R.damaged_images(S, cls, pitch, seed)
    for w in (0, 10, 50):
        if w == 0:
            ideal = dam
        else:
            al = np.zeros(1024)
            end = min(1024, onset + w)
            al[onset:end] = np.linspace(1 / (w + 1), w / (w + 1), end - onset)
            al[end:] = 1.0
            ideal = (1 - al[:, None]) * cln + al[:, None] * dam
        tr, rt = R.noisy_scan(ideal, pitch, seed)
        out[f"A{w}_image"], out[f"A{w}_p"] = small(tr, rt), R.alarm_scores(tr, rt, pitch)
    out["A_onset"], out["A_pitch"], out["A_kind"] = onset, pitch, g["SURFACE_KINDS"][k]
    i = 0
    k, pitch = R.design(i)
    seed = R.SEED0 + 3000 + i
    S = R.surface(g["SURFACE_KINDS"][k], seed, pitch)
    tr0, rt0 = R.noisy_scan(g["simfast"].dilate(S, g["tip_schedule"]("clean", -1), pitch), pitch, seed)
    tr, rt = R.perturb(tr0, rt0, "glitch", np.random.default_rng([seed, 12345]), 2.0)
    y_gl = int(np.flatnonzero(np.abs(tr - tr0).max(axis=1) > 0)[0])
    out["C0_image"], out["C0_p"] = small(tr0, rt0), R.alarm_scores(tr0, rt0, pitch)
    out["C1_image"], out["C1_p"] = small(tr, rt), R.alarm_scores(tr, rt, pitch)
    out["C_glitch_line"], out["C_pitch"], out["C_kind"] = y_gl, pitch, g["SURFACE_KINDS"][k]
    out["tau_official"], out["tau_strict"] = R.TAU["official"], R.TAU["strict"]
    np.savez_compressed(R.HERE / "results/example_scans.npz", **out)
    print({k: (v.shape if hasattr(v, "shape") else v) for k, v in out.items()})


if __name__ == "__main__":
    main()
