# 2.4: largest normalized errors by parameter family (attempt, 16 Dec 2026)

**Not done: the estimator to analyse isn't saved anywhere.** The task's next decision asks for the largest
normalized errors by parameter family across the ten public columns (seeds 211–220) of the four-shot ridge
(0.431). The ridge code and its per-column outputs are not in the team repo or on this machine. 2.4-r4 also says
"No per-column access".

What was tried: `fit_attempt.py` is the team's saved lens-only fit (`tasks/2.4-lovro/baseline`) with a seed argument.
It was run in-process (`ColumnOracle`, not the TEM twin) on seed 211:
`PYTHONPATH=../ext/MLM3_Challenges python fit_attempt.py sub_211.json 211`.
It took 25 s and **scored 0.172**, below the nominal design (about 0.41). Its image analysis agrees with the public
model on only 5 of 17 settings (log-magnification offset 0.87 ± 1.10), so the fit runs away. All 12 lens parameters
score 0. So this script can't stand in for the ridge, and its errors say nothing about which families are hardest.

To answer the decision: rebuild the four-shot ridge (review 06 describes it: 64-design public bank at RNG 741185,
repeat 0.5, global 1.001, scale 0.65, family factors). Then run it on seeds 211–220 with `ColumnOracle` in-process,
and tabulate |error| / prior σ by family (z, half-width, gain, deflector gain, rotation).
