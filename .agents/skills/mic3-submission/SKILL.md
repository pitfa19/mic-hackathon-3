---
name: mic3-submission
description: The standard package for submitting any MIC Hackathon 3 task (paper, video, public code, form) and the order to build it in. Use when a task is picked for submission, when preparing or checking a submission, when splitting submission work across agents, or before filling the organizers' form. Load it before mic3-paper or mic3-video.
---

# MIC Hackathon 3 submission

Every submitted task ships the same **package**, built the same way, so three people and their agents can build packages in parallel and judges see one coherent team.

## The package (decided 16 Dec 2026)

| Part | Form field | Standard |
|---|---|---|
| Mini-paper | Documentation link | LaTeX, shared `mic3.sty`, 2 pages maximum, PDF hosted in the task's public repo. Skill `mic3-paper`. |
| Video | Video Pitch link | AlphaXiv-style animated explainer with the owner's own voice, about 2:00, hard cap 3:00, YouTube unlisted or a viewable Google Drive file. Skill `mic3-video`. |
| Code | Code Repository link | One public repo per task, linked at a specific commit, README that reproduces the headline number. Section "Code lane" below. |
| Form | everything else | Filled by the task owner from `python3 tools/submission.py form <id>`. |

Organizer rules, from the live form (https://tally.so/r/rD64k2) and https://kaliningroup.github.io/mic_hackathon_3/submissions/, checked 16 Dec:
- One form per team per challenge. All our solutions to one challenge go in one entry.
- Every link opens without login or payment.
- Work done before the official start is disclosed in the documentation. External code, datasets and pretrained models are credited.
- The team confirms it primarily developed the work, and grants (or not) public showcase permission.
- Deadline Thu 17 Dec 23:59 EST = **Fri 18 Dec 05:59 Zagreb**. Team target: submitted by 04:00 Zagreb.

## Who does what

The **task owner** (the `owner` field in `tasks/<id>/task.json`) decides to submit, writes all prose (`\owner{}` slots, the 500-character description, the narration), records the voice, says yes before anything goes public, uploads the approved video and presses submit on the form.

The **agent** builds everything else: numbers, figures, tables, animations, cards, references, disclosure and credit lists, the public repo export, and the checks. Where prose belongs, the agent leaves the facts the owner needs beside the slot.

## Evidence rules

These bind every number in the paper, video, README and form.

1. **Frozen source.** Numbers come from `RESULTS.md`, `task.json` and result files at one commit, recorded as `results_commit` in `submission.json`. A new result means a new freeze, then every lane refreshes.
2. **Same scorer.** Baseline and ours use the same scorer, split, seeds and hardware, named next to the number.
3. **Named scope.** Say local replay or organizer scorer, synthetic or experimental, and how many cases.
4. **Show the loss.** Where the method loses, the paper and video say so. A clean negative is a valid submission.
5. **Disclosure.** `prior_work` lists everything that existed before 15 Dec 16:30 Zagreb (the hacking start): the 14 Dec baselines in `shared/*/BASELINE.md`, `archive/swarm/` runs, earlier commits (`git log --before="2026-12-15 16:30" -- <paths>`).
6. **Credit.** `credits` lists organizer starter code, upstream libraries and methods (for example Atomap), datasets with their source links and pretrained weights. `ai_tools` lists the coding agents and models used.

## Steps

1. **Scaffold.** `python3 tools/submission.py new <id>` creates `tasks/<id>/submission/` with `submission.json`, `paper/` and `video/`. Done when the folder exists and is committed.
2. **Freeze.** Fill `submission.json`: `results_commit`, `headline` (metric, baseline, ours, cases, scorer), `prior_work`, `credits`, `ai_tools`, `modality_tags` (from the form list in `tools/submission.py`, include "Claude API credits" when used), `keywords`. Done when each headline value is traceable to a file line at `results_commit`.
3. **Three lanes in parallel.** Each lane writes only its own paths and reads `submission.json` and `paper/figures/` as shared inputs, so separate agents or threads can run them at once.
   - Paper lane: skill `mic3-paper`, writes `submission/paper/`.
   - Video lane: skill `mic3-video`, writes `submission/video/`.
   - Code lane: below, writes the public repo.
4. **Owner pass.** The owner writes the prose slots, the description and the narration, and records the voice. The agent rebuilds the PDF and the video afterwards.
5. **Gate.** `python3 tools/submission.py check <id>` prints `READY`. Each line it prints is one gap. Done only on `READY`.
6. **Submit.** Keep contact details only in ignored `shared/submission-kit/team.local.json`, copied from the team template. The owner pastes `python3 tools/submission.py form <id>` into the form. Then set `"status": "submitted"` in `submission.json`, run `python3 tools/board.py --set <id> done`, and commit both.

## Code lane

The working repository is public. Keep drafts and restricted inputs outside it. See [the submission guide](../../../SUBMISSION.md) for signed-out checks. Each submitted task gets its own public repo, created only after the owner says yes: `gh repo create pitfa19/mic3-<id>-<short-slug> --public`.

Export into it:
- the code that produces the headline number, with its environment file (`requirements.txt` or `pyproject.toml`);
- `paper.pdf`, copied from `submission/paper/main.pdf`;
- `README.md` with these sections: one-paragraph summary (the form description), results table (same numbers as the paper), one-command reproduction, data (source links, with download steps for large inputs), disclosure and credits (from `submission.json`), team, links to video and paper.

Keep inputs over a few MB, `data/local/`, credentials, private links, machine paths (Karla, mini) and other tasks out of the export.

Pin the links to the pushed commit: `links.repo` = `https://github.com/pitfa19/<repo>/tree/<sha>`, `links.paper` = `https://github.com/pitfa19/<repo>/blob/<sha>/paper.pdf`. Done when a logged-out browser (`curl -sI <url>` returns 200) opens both and the README command reproduces the headline number in a fresh clone.
