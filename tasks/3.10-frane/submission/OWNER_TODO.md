# What only Frane can do · task 3.10

Form deadline: **Fri 18 Dec, 05:59 Zagreb**. Team target: 04:00. Everything here is local. Nothing has been published, sent or asked.

Already done: the frozen detector and its one final score (35 of 40 caught, 1 of 10 clean scans alarmed, simulated damage), a **robustness table made after the final result** (`solutions/frane/ROBUSTNESS_PLAN.md`, written before its runs; 550 new simulated scans and 30 training scans), clean package code with tests, one command that rebuilds every number and figure from saved results (`python3 reproduce.py`, seconds, no 1.7 GB data), a command that runs the alarm on a folder of scans (`run_alarm.py`), the task record and board pages, a 2-page paper PDF with empty text slots, a teammate review sheet (`REVIEW.md`), and a ready export copy in `~/mic-agents/export310`. No video was built (not asked).

## Your list, in order

1. **Team review first.** Send [REVIEW.md](REVIEW.md) to Fabijan and Lovro.
2. **Send the question to the organisers (or decide not to).** Is training on our own simulator runs allowed, and does mean or median delay decide the ranking? **The entry depends on the first answer**: all 74,000 training scans were simulated with the organisers' digital twin. Nothing was sent. Draft: "Is it permitted to generate additional synthetic training and clean-calibration scans with the provided digital twin, besides the 150 public training scans? For delay at false-alarm rate at most 5 %, does mean or median penalised delay decide the ranking?" Use the challenge's contact channel; the address is on the challenge page, not copied here.
3. **Fill in the names.** `shared/submission-kit/team.json`: team name, surnames, emails, affiliations, roles. Then replace the `TODO` names at the top of `paper/main.tex`.
4. **Write the paper text.** Open `paper/main.tex` and replace each red `\owner{...}` (6 slots: summary, problem, approach, Fig. 1 caption, results, limits). The facts are in the `% facts` comments above each slot. **Say first that all damage is simulated.** Use the wording below.
5. **Write the description** in `submission.json`, field `description`, 500 characters at most.
6. **Check three things only you can confirm:**
   - `ai_tools`: version 1 and the first plan came from an earlier agent session whose tool is not named in the notes. Name it. Add the tag "Claude API credits" only if API credits were used.
   - `prior_work`: 20 of the 50 validation scans were used in older repo work (the baseline was scored on them and their labels were read). It is written into the paper and `submission.json`.
   - Whether you are happy that one checkpoint was picked from several and that public training scans took part in that decision. Both are disclosed.
7. **Terms of the organisers' material (unclear, so we are careful).** The organisers' package has no licence text. SimuScan's licence is not stated in it; afMLevel is CC BY 4.0 (credited). Therefore: no organiser image, scan file or code is in the export, and the figures show only scans from **our own runs of their simulator** on analytic surfaces (the first scans of our robustness sample, not picked). The saved results keep only scan ids, classes, onset, alarm line and source labels. If the organisers confirm that showing real-image examples is fine, a figure with a real-image scan could be added. Until then leave it as it is.
8. **Say yes or no to publishing.** The public code is ready in `~/mic-agents/export310`. It goes online only after your yes. Pick a licence for our code too (none yet). After the push: put the pinned links into `submission.json` and `main.tex`, rebuild with `tectonic main.tex` from `paper/`.
9. **Video.** Not built. If you want one, the video lane (`mic3-video`) can start from the facts in `main.tex`.
10. **Send the form.** `python3 tools/submission.py form 3.10` prints the answers. You tick the two agreement boxes yourself.

## Wording to keep (the numbers are in `out/tables.md` after `python3 reproduce.py`)

- "Clearly better than the organisers' baseline (35 vs 16 of 40, mean delay 74.5 vs 283.2 lines); about level with the best public entry we found (33 of 40, their own number, not rerun, p = 0.76)." Never "ahead" or "best".
- Always: **simulated damage**; **1 of 10 clean validation scans alarmed**; both alarms among the 40 public clean scans are on outside images (2 of 6; 0 of 34 on analytic surfaces); **3 of 8 caught on real DNA surfaces** (public training scans); **20 validation scans were used in older repo work**; a checkpoint was picked from several and public training scans were used in that decision; whether training on the organisers' simulator is allowed is an open question to them.
- State plainly, from the table made after the final result: **one glitch line often triggers a false alarm** (2 nm on 300 pixels of one line: 64 of 120 new simulated clean scans, about half of the public clean training scans; the independent review saw 21 of 30 and 13 of 30), and **the typical delay of 3 lines needs an abrupt onset** (median 18.5 lines for a change spread over 10 lines, 42 for 50 lines; double tips suffer most).

## Words used here

- **Delay**: lines from the true onset to the alarm. An alarm before the onset (early) or none (missed) costs the rest of the scan.
- **Official rule**: the organisers' threshold, at most 2 of the 40 public clean scans alarm. **Strict limit**: at most 38 of 1,000 new simulated clean scans alarm (upper 95 % limit 4.95 %).
- **Abrupt onset**: the tip changes within one line (the simulator's default for fracture, double tip, debris). **Glitch line**: a step of a few nm on part of one line, as a spike on a real instrument could cause.
- **Outside images**: scan surfaces the simulator cannot make itself (SimuScan, afMLevel); the others are **analytic surfaces**.
- **Robustness table**: Table 2 and Fig. 2(b, c), made after the final result on new simulated scans and training scans only, with the detector frozen. It cannot change the headline.

## Space in the paper

The PDF has 2 pages with the slots empty. With about 60 / 110 / 160 / 20 / 180 / 160 words in the six slots (summary, problem, approach, caption, results, limits) it was checked to stay on 2 pages. Much longer text pushes the references to a third page.

## One command each

- Rebuild everything: `cd tasks/3.10-frane/solutions/frane && python3 reproduce.py` (needs numpy, scipy, matplotlib).
- Tests: `python3 -m unittest discover -s tests` (adds torch).
- Alarm on a folder: `python3 run_alarm.py FOLDER --out alarms.csv`.
- Do **not** rerun the final validation scoring (`eval_final_once.py` in the work folder). It was used once.
