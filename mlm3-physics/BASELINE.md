# MLM3 physics tasks (2.4, 3.24, 3.23, 2.5), measured 14 Dec 2026

The agent that ran these was cut off by a server restart. Numbers are from the logs in `baselines/`, plus two commands rerun afterwards (marked).

Run from `MLM3_Challenges/` with `PYTHONPATH=.` and `../.venv/bin/python`.

| Task | What ran | Score printed | Wall time |
|---|---|---|---|
| 2.4 Column, L1 seed 3 | `python -m mlm3.column_oracle.score ../baselines/titan_l1_submission.json` (nominal design, rerun) | 0.412 (accuracy 0.366, interval 0.480) | seconds |
| 2.4 Column, L1 seed 3 | same scorer on `titan_l1_fit_submission.json` (quick lens-only fit) | 0.437 (accuracy 0.400, interval 0.491) | seconds |
| 3.24 S1-a seed 3 | `../baselines/sem_s1_example.py S1-a 3` (organisers' example pipeline, rerun) | 0.0, failed the resolution check (3.42 nm, target 2 nm) | 34 s |
| 3.23 S2-a seed 3 | `sem_s2_example.py` | 0.018 (in-focus fraction 0.34, height error 1619 nm) | 249 s |
| 3.23 S2-c seed 3 | `sem_s2_example.py` | 0.004 (in-focus fraction 0.84, height error 17786 nm) | 249 s |
| 3.23 S3-d seed 3 | `sem_s3_example.py` | flat plane 0.119, shading without truth 0.152, upper bounds 0.809 and 0.913 | 323 s |
| 2.5 Au specimen | `python -m mlm3.hrtem_desc tem_hrtem_surrogate/baseline_desc_solution.py` | 0.0000, 1 of 17 specimens | 13 s, 0.9 GB RAM |

2.5 data: one training patch downloaded from NOMAD without login (`data_nomad_patch/`, 3 MB). The 17-specimen run was stopped unfinished.
