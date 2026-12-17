# What only Frane can do · task 1.14

Form deadline: **Fri 18 Dec, 05:59 Zagreb**. Team target: 04:00. Everything here is local. Nothing has been published or sent.

Already done: code, results, figures, tables, references, a paper PDF with empty text slots, and a 2:01 video with a computer voice. **The draft video is out of date, see "What the draft video says wrongly" below. It was not re-rendered.**

Changed after the independent review (17 Dec): one baseline ladder (mean curve, straight lines, cubic, learned with even points, learned with chosen points), a data-size total that counts the calibration curves and the model (the old "9 times fewer bytes" is withdrawn), the same-map warning next to every headline, the failed third-dataset claim in the summary facts. Teammate sheet: `REVIEW.md`.

## Your list, in order

1. **Fill in the names.** `shared/submission-kit/team.json`: team name, surnames, emails, affiliations, roles. The team shares this file, so agree on it first. Then replace the `TODO` names at the top of `paper/main.tex`.
2. **Write the paper text.** Open `paper/main.tex` and replace each red `\owner{...}`. There are 6. Facts are below and also above each slot in the file.
3. **Write the description** in `submission.json`, field `description`. 500 characters at most. The paper summary can be the same text.
4. **Write and record the narration.** About 300 words for 2 minutes. Save it as `video/narration.m4a` and delete `video/narration.wav`, which is the computer voice.
5. **Check three things** nobody else can confirm:
   - The AI tools list in `submission.json`. If the team used Claude API credits, add the tag "Claude API credits".
   - The list of what existed before 15 Dec 16:30 (`prior_work`).
   - The second dataset is for non-commercial use, share alike. We show numbers from it with credit and do not copy the data. The third dataset is non-commercial and allows no changed copies, so we give only numbers and the citation, no pictures of it. Say if you see it differently.
6. **Say yes or no to publishing.** A ready copy of the public code is in `~/mic-agents/export114`. It goes online only after your yes. Pick a licence for our code too, there is none yet.
7. **Upload the video** to YouTube as Unlisted, with the title `MIC Hackathon 3 · Task 1.14 · Reconstruct sparse force curves`.
8. **Send the form.** `python3 tools/submission.py form 1.14` prints the answers. You tick the two agreement boxes yourself.

An agent can do the steps in between: put in the links, rebuild the paper and the video, and run the check. Paper command, from `paper/`: `tectonic main.tex`. Tested with filler text: summary 60, problem 60, approach 95, Fig. 1 caption 20, results 150 and limits 90 words still fit on two pages. More than that needs a cut somewhere.

## Words used here

- **Force curve**: 150 force values while the tip comes down, touches and pulls away. One per pixel.
- **Peak force**: the hardest push. **Adhesion**: how hard the tip sticks before it lets go.
- **Curve error**: the typical distance between the rebuilt and the measured curve, in % of that curve's full height.
- **Straight lines**: the simple method we compare with. Connect 15 evenly spaced points.
- **Offset**: the same amount added to every force value of a curve, for example because the zero level was not removed.
- **Offset-safe version**: our final method with the points chosen again so that an offset does not matter. Tested on development rows only, **never on the final rows**. Please do not mix it with the 1.07 % result.
- **Simpler version**: an earlier form of our method. One group instead of 8, evenly spaced points. Some tests were done only with this one, so please do not write "our final method" for them. They are marked **(simpler)**.

## Facts for each paper slot

**1. Summary and description (2-3 sentences)**
- We keep 15 of 150 points and rebuild the rest, learning from full curves measured first. **The reduced sampling is done in software**: every curve was measured in full, 135 of 150 samples were hidden, no instrument recorded fewer points.
- **Lead with the useful operating point:** with 200 to 1,000 calibration curves the final method needs 451 to 667 kB for 10,000 curves against 1,660 kB for lossless compression, at 1.25 to 1.12 % curve error on development rows (straight lines 5.70 %).
- Next to it, the final test, 2,500 curves, scored once: curve error 7.21 % with straight lines, 1.07 % with ours. **That model used 7,000 calibration curves and is bigger than lossless** (2.29 against 1.66 MB).
- Adhesion error 4.94 % and 0.53 %. Peak force is a tie (0.12 and 0.13 %).
- **Say it right next to the headline:** the 2,500 curves are neighbouring rows of one map, the same sample, probe and scan the model learned from. They are not 2,500 independent cases, and earlier versions had already scored part of these rows (50-99 and the whole map). In 5 blocks of 5 rows ours was better in 5 of 5 (intervals from 5 blocks are rough and probably too narrow).
- **Say what the learned curves cost:** the 7,000 calibration curves of the headline model plus the model make 2.29 MB for a 10,000-curve map, more than ordinary lossless compression (1.66 MB). 200 calibration curves cost 0.45 MB for 1.25 %, 1,000 curves 0.67 MB for 1.12 % (development rows). Straight lines cost 0.32 MB for 5.70 % on the development rows (the rows of 1.25 and 1.12 %) and 7.21 % on the final rows (the rows of 1.07 %).
- On a new material without new full curves it loses: 4.02 % for straight lines, 10.79 % learned (simpler version), 9.93 % (final method, extra test after the final result, development rows; the new material is a split of the same map).
- Third dataset: the plan's main claim (5, 10 and 25 % of the points) failed, 13 and 26 points passed on 4 of 4 areas (simpler).

**2. Problem**
- Nanosurf asks whether fewer points plus machine learning can be good enough.
- They want rebuilt curves, data size, error, and one measured property.
- Our map: 100 x 100 pixels, a blend of two polymers, two scan directions.
- After the tip lets go it rings, one wave about every 7 samples. 15 even points are 11 samples apart, so straight lines cut through the waves.
- Earlier work: others compressed force curves after measuring them fully, learned where to place sensors, or rebuilt images from sparse scans. You may write: "we found no earlier work that rebuilds force curves from fewer points in a brief search". Please do not write "first".

**3. Approach**
- Learn from 7,000 full curves. Sort them into 8 groups. For each group, learn the average curve and how the points move together.
- Choose 15 moments to measure, the same for every curve. They are the ones that tell the most about the curve, its peak and its adhesion.
- For a new curve, see which groups fit the 15 values, then fill in the other 135.
- This is statistics, not a neural network.
- Baseline ladder, 15 points, development rows 0-69, every step on the same curves: mean curve alone 14.26 %, mean curve plus straight lines 6.40 %, straight lines 5.70 %, cubic spline 5.51 %, learned with even points 1.33 %, learned with chosen points 1.06 %. Cubic is not a real step (better than lines in 5 of 7 tests at 15 points, worse at 8 and 38). The average curve alone is far worse than straight lines.
- **Learning gives about 94 % of the gain, choosing the points about 6 %** (5.70 to 1.33 is 4.38 points, 1.33 to 1.06 is 0.26 points). On the final rows, with the other model for even points: 7.21 to 1.28 to 1.07, so 97 % and 3 %. The final model with even points was never scored on the final rows.
- The development numbers are slightly optimistic: about 60 variants were compared on those rows.

**4. Fig. 1 caption (one sentence)**
- Left: full curves to learn from. Middle: the 15 chosen points. Right: rebuilt curve over the measured one.

**5. Results, including the loss**
- Curve error is about 6.7 times smaller, adhesion error about 9 times smaller, in both scan directions.
- With 8 points: 15.94 % and 1.52 %. With 38 points: 3.80 % and 0.63 %.
- With even points only, another model of ours (kernel ridge) gives 1.28 % at 15 points on the final rows. That is the saved number for "learned, even points" there.
- 15 points are enough for adhesion and peak, not for stiffness. The stiff/soft map agrees 0.77 with the full one (1 is identical), and 0.90 with 38 points (simpler).
- **The loss:** on a material it has never seen, 10.79 % against 4.02 % for straight lines. 50 full curves of the new material bring it to 3.17 % (simpler).
- **Extra test after the final result** (final method, same test, development rows, plan written first in `new_material/PLAN_FINAL_METHOD.md`, mean of 3 random draws of the added curves): 0 curves 9.93 % (loses, peak 0.85 against 0.29 %), 50 curves 1.50 %, 200 curves 1.21 %, straight lines 4.02 %. Same map, not another sample or probe. Call it "extra test, after the final result".
- Second dataset, 12 maps from another instrument: with 50 full curves of the new map it won on 12 of 12. About 7 times smaller error on 9 maps used in development, about 5.5 times on 3 final maps (simpler).
- **Offset test** (development rows, 15 points): with an offset of 25 % our final method goes from 1.06 % to about 12 %. Straight lines stay at 5.70 %, so we lose. The offset-safe version stays at 1.08 %.
- **Third dataset, mixed result** (simpler). Mixed plastics, 4 separate areas, 50 full curves of each map first, scored once. **Passed:** with 13 and 26 points it beat straight lines on all 4 areas. **Failed:** our main claim was for 5, 10 and 25 % of the points, and that did not hold, mostly because of adhesion. On one material (PS-LDPE) with 25 % of the points, straight lines had 2.4 times less error. If you mention this dataset, please give both halves.
- You may add, only with the word "exploratory": our final method had 0.1 to 0.5 % error on the two block copolymers and 1.5 to 1.9 % on PS-LDPE. We had set no pass rule for it and tried it once.

**6. Limits and next steps**
- It does not save scan time (we dropped points in software). Data size, one map of 10,000 curves, with the calibration curves and the model counted: raw 3,020 kB, ordinary lossless 1,660 kB, straight lines 320 kB (5.70 % on development rows, 7.21 % on final rows). Final method with 200 calibration curves 451 kB (1.25 %, development rows), 1,000 curves 667 kB (1.12 %, development), 5,000 curves 1,747 kB (1.06 %, development), 7,000 curves 2,287 kB (1.07 %, final rows, the headline model, **larger than lossless**; it only wins for maps of more than 14,678 curves). Simpler version with 500 curves 464 kB (2.14 %). The old "9.4 times fewer bytes per curve" and "6.8 times" counted too little and are withdrawn. Do not write them.
- Accuracy next to each calibration size is a measured value only (development rows, random calibration curves, mean of 5 draws; 7,000 is the final-rows number). Reusing calibration curves for another map is not measured.
- If everything is measured anyway, ordinary lossless compression is smaller than the headline model with its 7,000 calibration curves.
- An offset in the force breaks our final method. The example file has the offset already removed, the 12 Bruker maps do not. The offset-safe version solves this for 15 and 38 points. With 8 points it costs too much (1.51 % becomes 1.63 %) and fails our own rule.
- A shift in time is not solved. One sample nearly doubles the error.
- With many points, straight lines can be as good or better (third dataset: the plan's main claim for 5, 10 and 25 % of the points FAILED, 13 and 26 points passed). Say the failed claim in the text, not only in the README.
- A warning signal caught 94 % of the failures, but about 60 % of the good cases also gave an alarm (70 % on the final maps).
- The final rows are neighbouring rows of the same map, sample, probe and scan as the learning curves, and older methods had been scored on them before. They are not completely fresh and not independent cases.
- Nobody has tried this on the instrument. We removed points in software.
- The final method was run on the new-material split (see the extra test above). The test that would settle it: a different sample, recorded with fewer points on the real instrument, with 0, 50 and 200 full curves.

## Facts for the narration, shot by shot

| Time | Words | What the viewer sees | Say something about |
|---|---:|---|---|
| 0:00 | 10 | title | who we are, the task |
| 0:05 | 25 | a real curve draws itself | the tip pushes, sticks, lets go. 150 numbers per pixel |
| 0:15 | 22 | 15 points and straight lines | 1.5 million numbers per map. Straight lines miss the waves, 12 % error on this curve |
| 0:24 | 30 | many full curves, two colours | learn from full curves, 8 groups, two materials in the sample |
| 0:36 | 25 | 15 blue lines | the same 15 moments for every curve, most where the tip lets go |
| 0:46 | 27 | the blue curve follows the measured one | 15 measured, 135 computed, 1.1 % error. A typical curve, not the best one |
| 0:57 | 25 | adhesion map and two error maps | darker red means a bigger error. Ours is much paler |
| 1:07 | 35 | bars | 7.21 to 1.07 %. Adhesion 4.94 to 0.53 %. Peak is a tie. Scored once, on neighbouring rows of the same map |
| 1:21 | 33 | the red curve goes wrong | new material: 10.79 % against 4.02 %. 50 new full curves bring it to 3.17 % |
| 1:34 | 25 | 12 maps, points move left | another polymer, another instrument, 12 of 12 with 50 full curves |
| 1:44 | 23 | four limits, one small line on the third dataset | not scan time, and the data saving needs full calibration curves: with them the headline model is larger than lossless compression. Not for stiffness at 15 points. Third dataset: passed with 13 and 26 points, main claim failed |
| 1:53 | 8 | end card | where the code is |

Shots 1:21 and 1:34 use the simpler version. The screen says so in small print.

## What the draft video says wrongly (not re-rendered)

The 2:01 draft with the computer voice (`video/build`, `video/clips`, `video/scenes.py`, `video/scratch.txt`) was made before the review. Do not use it as it is.

1. **Limits shot (`scenes.py` line 121, scratch line `limits`)**: "It saves data. It does not make the scan faster." and "It saves data, not scan time." Without the calibration curves and the model this is wrong: the headline model needs more bytes than lossless compression for one map.
2. **Result shot (scratch line `result`, "2500 curves, scored once")**: no mention that these are neighbouring rows of one map, the same sample the model learned from, and not independent cases.
3. **Result shot**: shows only straight lines against ours. The ladder (mean curve, cubic, learned with even points) is missing, so it looks as if the point choice made the gain. About 94 % of it is learning.
4. **Limits shot**: the third-dataset line says "passed with 13 and 26 points, failed its main claim at 5 to 25 %" in small print only. The narration has to say both.
5. **"Second" shot ("it wins on 12 of 12 maps")** does not say it is the simpler version with 50 full curves of each new map, which is also calibration data.
6. Nothing in the draft claims 9.4 or 6.8 times, but an owner narration that follows the old table above would have.
