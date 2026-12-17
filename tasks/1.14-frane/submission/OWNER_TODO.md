# What only Frane can do · task 1.14

Form deadline: **Fri 18 Dec, 05:59 Zagreb**. Team target: 04:00. Everything here is local. Nothing has been published or sent.

Already done: code, results, figures, tables, references, a paper PDF with empty text slots, and a 2:01 video with a computer voice.

## Your list, in order

1. **Fill in the names.** `shared/submission-kit/team.json`: team name, surnames, emails, affiliations, roles. The team shares this file, so agree on it first. Then replace the `TODO` names at the top of `paper/main.tex`.
2. **Write the paper text.** Open `paper/main.tex` and replace each red `\owner{...}`. There are 6. Facts are below and also above each slot in the file.
3. **Write the description** in `submission.json`, field `description`. 500 characters at most. The paper summary can be the same text.
4. **Write and record the narration.** About 300 words for 2 minutes. Save it as `video/narration.m4a` and delete `video/narration.wav`, which is the computer voice.
5. **Check three things** nobody else can confirm:
   - The AI tools list in `submission.json`. If the team used Claude API credits, add the tag "Claude API credits".
   - The list of what existed before 15 Dec 16:30 (`prior_work`).
   - The second dataset is for non-commercial use, share alike. We show numbers from it with credit and do not copy the data. Say if you see it differently.
6. **Say yes or no to publishing.** A ready copy of the public code is in `~/mic-agents/export114`. It goes online only after your yes. Pick a licence for our code too, there is none yet.
7. **Upload the video** to YouTube as Unlisted, with the title `MIC Hackathon 3 · Task 1.14 · Reconstruct sparse force curves`.
8. **Send the form.** `python3 tools/submission.py form 1.14` prints the answers. You tick the two agreement boxes yourself.

An agent can do the steps in between: put in the links, rebuild the paper and the video, and run the check. Paper command, from `paper/`: `tectonic main.tex`. The text has room: about 60, 95, 120, 150 and 90 words for the five paragraphs still fit on two pages.

## Words used here

- **Force curve**: 150 force values while the tip comes down, touches and pulls away. One per pixel.
- **Peak force**: the hardest push. **Adhesion**: how hard the tip sticks before it lets go.
- **Curve error**: the typical distance between the rebuilt and the measured curve, in % of that curve's full height.
- **Straight lines**: the simple method we compare with. Connect 15 evenly spaced points.
- **Simpler version**: an earlier form of our method. One group instead of 8, evenly spaced points. Some tests were done only with this one, so please do not write "our final method" for them. They are marked **(simpler)**.

## Facts for each paper slot

**1. Summary and description (2-3 sentences)**
- We keep 15 of 150 points and rebuild the rest, learning from full curves.
- Final test, 2,500 curves, scored once: curve error 7.21 % with straight lines, 1.07 % with ours.
- Adhesion error 4.94 % and 0.53 %. Peak force is a tie (0.12 and 0.13 %).
- On a new material without new full curves it loses: 4.02 % for straight lines, 10.79 % learned (simpler).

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
- Most of the gain comes from the learning: 5.70 % with straight lines, 1.33 % with learning on even points, 1.06 % with chosen points (development rows).

**4. Fig. 1 caption (one sentence)**
- Left: full curves to learn from. Middle: the 15 chosen points. Right: rebuilt curve over the measured one.

**5. Results, including the loss**
- Curve error is about 6.7 times smaller, adhesion error about 9 times smaller, in both scan directions.
- With 8 points: 15.94 % and 1.52 %. With 38 points: 3.80 % and 0.63 %.
- With even points only, another model of ours gives 1.28 % at 15 points.
- 15 points are enough for adhesion and peak, not for stiffness. The stiff/soft map agrees 0.77 with the full one (1 is identical), and 0.90 with 38 points (simpler).
- **The loss:** on a material it has never seen, 10.79 % against 4.02 % for straight lines. 50 full curves of the new material bring it to 3.17 % (simpler).
- Second dataset, 12 maps from another instrument: with 50 full curves of the new map it won on 12 of 12. About 7 times smaller error on 9 maps used in development, about 5.5 times on 3 final maps (simpler).

**6. Limits and next steps**
- It saves data, not scan time. About 9 times fewer bytes per curve, about 7 times with the 500 full curves counted (simpler).
- It needs full curves first. About 500 for the simpler version. The final one gets 1.25 % with 200 and 1.12 % with 1,000.
- If everything is measured anyway, normal file compression does better.
- A warning signal caught 94 % of the failures, but about 60 % of the good cases also gave an alarm (70 % on the final maps).
- The final rows are from the same sample and scan, and older methods had been scored on them before. So they are not completely fresh.
- Nobody has tried this on the instrument. We removed points in software.
- The test that would settle it: a new sample, recorded with fewer points on the real instrument, with 0, 50 and 200 full curves.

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
| 1:07 | 35 | bars | 7.21 to 1.07 %. Adhesion 4.94 to 0.53 %. Peak is a tie. Scored once |
| 1:21 | 33 | the red curve goes wrong | new material: 10.79 % against 4.02 %. 50 new full curves bring it to 3.17 % |
| 1:34 | 25 | 12 maps, points move left | another polymer, another instrument, 12 of 12 with 50 full curves |
| 1:44 | 23 | four limits | saves data, not scan time. Needs full curves. Not for stiffness at 15 points |
| 1:53 | 8 | end card | where the code is |

Shots 1:21 and 1:34 use the simpler version. The screen says so in small print.
