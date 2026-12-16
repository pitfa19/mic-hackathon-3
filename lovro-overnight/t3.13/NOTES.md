# 3.13 Skill Factory: just started (not a submission)

* Bench: `python -m mlm3.skills t3.13/skills --seeds 3` (in ext/MLM3_Challenges, root .venv, TEM twin started as in t3.11/NOTES.md).
* The organisers' example `tem_autofocus` passes 2/2 seeds in 7 s (task score ≈ 0.98). Its ±2 µm first search span is
  narrower than the ±3 µm start range: widen it before submitting.
* `skills/center_c2_aperture.py` (spot centred with beam shift, spread beam centred with the aperture) **does not work yet**:
  0/3 seeds. In the twin the spread beam's walk is apE·w plus an intensity-shift term (`S.ishift`, default 2000, engine/core.py:599),
  so nulling the walk leaves the aperture about 60 µm off. One twin unit is 20 µm (column.py:76), so the 0.01 threshold is 0.2 µm.
  A different observable is needed (e.g. the aperture-edge clipping of the spread disc, column.py:149).
* `eucentric_height`: port `sol.eucentric` from t3.11 (walk at α ± 0.5°, −30 µm defocus, 21.5 kx; < 0.05 µm in 6–13 s).
* `find_particles` and `raster_count`: not started.
* `dev_run.py TASK SEEDS` runs one skill against the truth check; logs go in `logs/`.
