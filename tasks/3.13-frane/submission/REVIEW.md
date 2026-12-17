# Review sheet for teammates · task 3.13 (AI skill factory)

Please read this before the text is written. You do not need to run a simulator; the checks say where each number comes from. Everything is **simulator only**.

## What is claimed

A language model (Claude Opus 5.5) wrote five small Python skills for the organisers' simulated TEM, inside a fixed loop (the factory). The finished skills run without any language model. **The submitted skills score 0.942: 25 of 25 runs passed on seeds 701-705; the counting skill passed 14 of 14 on seeds 701-714; organisers' scorer, simulator only.** The organisers' example skills scored 0.193 on seeds 1-3 (only autofocus present, so a rough comparison).

**Say early:** three of five skills come from the factory alone. An AI coding agent outside the factory later changed `find_particles` (about 60 lines) and rewrote `raster_count`. A colleague's working recipe was in one work order (`eucentric_height`). Three label lines were added by hand.

## Claims and where to check them

| Claim | Number | Where |
|---|---|---|
| Submitted skills, seeds 701-705 | 25/25, scores 0.968, 0.980, 0.991, 0.856, 0.918, mean 0.942 | `solutions/frane/results/acceptance_701_714.jsonl`, `python3 runner/judge.py results/acceptance_701_714.jsonl` (version B) |
| Counting skill, seeds 701-714 | 14/14, median error 2.0 %, largest 7.0 % | same file; rule written before the run: `runner/RULE.md` |
| Skills are the submitted ones | checksums, identical to the factory's for three of five | `shasum -a 256 -c SHA256SUMS`, `tests/test_package.py` |
| Run-time rules (no language model, no hidden truth, no files or network) | none found by reading the source | `tests/test_package.py` (class `SkillFiles`); the independent review of 17 Dec read the older file the same way |
| Factory cost | 34 AI calls (1, 3, 2, 14, 14), 648,960 tokens in, 354,200 out, 61 min AI, 85 min simulator | `factory/logs/*.jsonl`, `tests/test_package.py` (class `FactoryAccounting`) |
| Agent cost | 73 calls, about 15.8 M tokens in, 78 k out, **partly counted** (both skills and a comparison together) | `HISTORY.md`, `README.md` |
| Origin of the skills | table "Who made what" | `solutions/frane/README.md`, `HISTORY.md` |
| Older versions (never quoted as submitted) | stored camera axes 25/25, 0.946 on 601-605; 36/36 on 401-428 (factory 19/36) | `results/independent_601_605.txt`, `results/final_401_428.jsonl` (recomputed in the tests) |
| Lovro's aperture skill | 0/10 on 501-510 only after the beam setting of the scorer's start state changed; 10/10 when restored | `results/teammate_501_510_first_run.txt`, `results/teammate_c2_walk_restored.txt` |

## Please look hard at these (our weak spots)

1. **The two hardest skills are not the factory's own output.** The agent saw true particle positions on development seeds 301-324 and fitted two size factors and one contrast limit; the factory saw only counts and scores. The organisers grade the factory itself and look at calls and twin time; the agent's calls are only partly counted. Is the origin sentence honest enough, and early enough in the text? (A factory-only rerun of the two skills is a separate effort and is not part of any number here.)
2. **Lacey carbon: `find_particles` fails, 0 of 6.** `raster_count` was not tested there.
3. **No tiling and stitching.** The brief says tile, stitch and count; `raster_count` counts from one or two wide images and misses some gold below about 5.5 nm.
4. **Version mix-ups.** The 0.946 and 36/36 numbers are from the older version with stored camera axes. Fig. 2(b) shows that older comparison and says so; please check nothing in the text reads as a result of the submitted file.
5. **Different seeds for the baseline.** 0.193 is on seeds 1-3, ours on 701-705, and the baseline is mostly missing skills.
6. **Seeds are few.** 5 runs per skill; the counting skill has 14. The organisers use 3 unseen seeds.
7. **The simulator builds up a hidden stage offset** in long sessions (3.6 um after about 60 runs); the acceptance test started on a fresh simulator. Times come from a shared computer.
8. **Fair to Lovro?** Read "About the teammate's skills" in `solutions/frane/README.md`. We say the aperture skill failed only after the start state changed, and that the factory's aperture skill started from an earlier teammate skill whose author the notes do not name.

## Questions we would like you to answer

- Who wrote `factory/start/center_c2_aperture.py`? (We need that person's agreement for any licence.)
- Which licence for our own code? (None yet.)
- Is Fig. 1 clear to a reader who has not seen the factory? Is it fair to draw the agent's work as "outside the factory"?
- Is anything missing from the disclosure (what existed before 15 Dec 16:30, what is credited, tools)?

## References checked

Checked online by the agent on 17 Dec: the DOIs of NumPy (10.1038/s41586-020-2649-2), SciPy (10.1038/s41592-019-0686-2) and scikit-image (10.7717/peerj.453) exist and match title, journal, volume, pages and year (Crossref); the two repositories (MLM3_Challenges, EDMORE) answer with HTTP 200. The EDMORE author list is copied from the README of the checkout used here; the organisers and the challenge title from the organisers' brief and the challenge README. Nothing was downloaded.

## How to rebuild

`cd tasks/3.13-frane/solutions/frane && python3 -m unittest discover -s tests && shasum -a 256 -c SHA256SUMS`. Figures: `figures/make.py` in `paper/` (reads only the saved results). Do not run the simulator on the MacBook (3.11 swarm).
