"""Electron dose per specimen, computed from a run's saved log and the settings that were fixed in the agent.

Settings (frozen `agent.py`): beam c2 = 21.0 for every image; survey = 4 tiles of 0.25 s at 10,000x; close-up = 0.5 s at 100,000x;
the beam is blanked while the stage moves. The simulator's own readout on a live run (`scripts/dose_check.py`, `saved/dose_calibration.json`)
gives a beam current of 1.886 nA and a dose rate of 16.65 electrons per square angstrom per second at the centre of the illuminated spot
(about 3 um across, so a 2 x 2 um survey and every close-up of the stop sit inside it). The model "rate x seconds of beam on at that
stage position" matched the simulator's `obs.dose_max` after every one of 120 images to 0.05 %.

What is computed per specimen, from the saved log only (no image needed):
  beam_on_s     seconds the beam was on (surveys 1 s each, close-ups 0.5 s each, only those within the time budget)
  max_dose      the largest dose at any stage position, electrons per square angstrom (survey 16.7 + 8.3 per close-up at that stop)
  mean_dose     mean over the stops visited
  electrons     total electrons sent into the column during the run (current x beam-on time / e), about 1.2e10 per second
The rate was read on one specimen (S12) and checked on a second (S22, other seed); it is assumed equal for all other runs, whose
beam settings were the same.
"""
import json

import numpy as np

from . import DATA

E_CHARGE = 1.602176634e-19
SURVEY_S, CLOSE_S = 4 * .25, .5


def calibration():
    return json.loads((DATA / "dose_calibration.json").read_text())["summary"]


def per_specimen(rec, tmax=60.):
    c = calibration(); rate = c["dose_rate_e_per_A2_s"]; cur = c["current_A"]
    S = [s for s in rec["surveys"] if s["t"] <= (tmax + 2.0 if rec["tmax"] <= tmax else tmax)]   # a survey that began before the budget ran out is counted whole
    stops = {s["stop"]: SURVEY_S for s in S}
    n_close = 0
    for q in rec["closeups"]:
        if q["t"] <= tmax and q["stop"] in stops:
            stops[q["stop"]] += CLOSE_S; n_close += 1
    on = np.array(list(stops.values())); dose = rate * on
    return dict(stops=len(S), closeups=n_close, beam_on_s=float(on.sum()), max_dose=float(dose.max()), mean_dose=float(dose.mean()), electrons=float(cur / E_CHARGE * on.sum()))


def table(tmax=60.):
    """Rows for the 33 training specimens (final run) and the 25 public-replay specimens, 60 s of microscope time each."""
    from .saved import run_records
    rows = []
    for tag, label in (("final", "train"), ("eval", "eval")):
        for sp, rec in run_records(tag).items():
            rows.append(dict(set=label, spec=sp, **per_specimen(rec, tmax)))
    return rows


def summary(rows):
    out = {}
    for k in ("train", "eval"):
        r = [x for x in rows if x["set"] == k]
        out[k] = {q: dict(mean=float(np.mean([x[q] for x in r])), min=float(min(x[q] for x in r)), max=float(max(x[q] for x in r))) for q in ("stops", "closeups", "beam_on_s", "max_dose", "mean_dose", "electrons")}
    return out
