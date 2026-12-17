# Storyboard · 1.14

Length 2:01. Every number on screen names its source. The Narration column is for Frane. Speak about 300 words in total, roughly the number given per shot. Facts for each shot are in [../OWNER_TODO.md](../OWNER_TODO.md). **The clips in `clips/` and the computer voice were made before the review and were not re-rendered: see 'What the draft video says wrongly' in OWNER_TODO.md.**

R = `solutions/frane/results/`

| # | Time | Beat | Visual (clip file) | On screen | Source | Narration (owner writes) |
|---|---|---|---|---|---|---|
| 1 | 0:00-0:05 | Title | `title` card | Task, title, team | submission.json, team.json | (about 10 words) |
| 2 | 0:05-0:15 | Problem | `clips/problem.mp4`: a real curve draws itself | peak force, adhesion, 150 numbers | R examples.json, curve 2629 | (about 25 words) |
| 3 | 0:15-0:24 | Problem | `clips/sparse.mp4`: 15 even points, straight lines miss the ringing | error 12.0 %, 1.5 million numbers (100 x 100 x 150) | R examples.json, curve 3215 | (about 22 words) |
| 4 | 0:24-0:36 | Approach | `clips/learn.mp4`: 36 full curves appear, two materials get colours | step 1, 8 groups | R examples.json, a/a.py `fit_predict` | (about 30 words) |
| 5 | 0:36-0:46 | Approach | `clips/choose.mp4`: the 15 chosen times appear | step 2, sample 74 | R examples.json | (about 25 words) |
| 6 | 0:46-0:57 | Approach | `clips/rebuild.mp4`: the curve is rebuilt over the measured one | step 3, 135 points, error 1.1 % | R examples.json, curve 3215 | (about 27 words) |
| 7 | 0:57-1:07 | Result | `clips/maps.mp4`: adhesion map and two error maps | colour scales in nN, development rows | R examples.json | (about 25 words) |
| 8 | 1:07-1:21 | Result | `clips/result.mp4`: bars grow | 7.21 and **1.07** %, 4.94 and 0.53 %, 0.12 and 0.13 % (a tie), 2,500 neighbouring curves of one map, not independent cases | R final_rows.json, Forward 15 | (about 35 words) |
| 9 | 1:21-1:34 | Limits | `clips/loss.mp4`: the learned curve goes wrong | 4.02, 10.79, 3.17 % | R new_material.json, cluster 0->1, simple_even | (about 33 words) |
| 10 | 1:34-1:44 | Result | `clips/second.mp4`: 12 maps, points move left | 12 of 12, 50 full curves, 26 of 255 points | R second_dataset.json | (about 25 words) |
| 11 | 1:44-1:53 | Limits | `clips/limits.mp4` | limits: no scan time saved, calibration curves and model make the headline model larger than lossless compression (R datasize.json), not stiffness; small line on the third dataset (13 and 26 points passed, the 5, 10, 25 % main claim failed) | solutions/frane/README.md, R third_dataset.json | (about 23 words) |
| 12 | 1:53-2:01 | End | `end` card | repo URL | submission.json `links.repo` | (about 8 words) |
