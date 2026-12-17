# 3.19 · When to stop SEM imaging

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L881-L895) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P0 · medium effort · Preliminary

Estimate carbide area fraction from quick/slow SEM pairs and decide whether to accept, take a slow scan, or abstain.

[Solutions](../../tasks/3.19-frane/solutions) · [Research](../../tasks/3.19-frane/research) · [Frane](../../tasks/3.19-frane/solutions/frane) · [dl4em notes](../../shared/dl4em/BASELINE.md)

**Local evidence** · On 124 unused BSE pairs of the same 12 regions: frozen rule cuts error from 5.12 to 3.32 pp at 75% answered (cost 5.11 vs 12.26 M us for always slow; beats random p=0.037; reviewer-reported within-state p=0.237, not reproduced), but 17 of 93 accepted answers (18%) are wrong, FAILING our 5% safety limit (12/17 at 5 kV). A post-hoc baseline, slow at 5 kV and quick otherwise, scores 3.18 pp at 100% answered for 4.90 M us (24/124 wrong): the rule's edge is only that it abstains.

All 774 image/mask pairs in Zenodo 21931379 share 12 masks of the same 12 regions (one HCCI alloy): this tests new microscopes, voltages and detectors, NOT new samples. The rule passed coverage (75%, CI 54-94%) and beat random with the same slow count (4.78 pp, expected cost 4.96 M us; difference -1.46 pp, CI -2.88 to -0.34, region-exchange p=0.037; reviewer-reported within-state p=0.237, not reproduced). Safety FAILED: 17 of 93 accepted (18%, CI 9-29%) exceeded 5 pp (16/17 straight from the quick image, 12/17 at 5 kV). Training mean 14.17 pp. Post-hoc baseline, slow at 5 kV and quick otherwise: 3.18 pp, 100% answered, 24/124 wrong, 4.90 M us; without refusals the rule scores 3.82 pp. Why it failed: (1) gate slopes differ 12.9x between held-out specimens, so 30 of 31 refusals fall on AsCast; (2) at 5 kV all four networks predicted 0.0-1.8% carbide on three overviews with 21.8-26.5% reference, so disagreement stayed low and 20-26 pp errors were accepted. Post-hoc idea: BSE-vs-SE disagreement, AUC 0.82. Earlier 12-region check (next to this only): 1.68 pp, 10/12 accepted, 0 wrong. Fabijan rebuilt all 96 exposed region estimates; on 240 synthetic specimens wrong acceptance moved only 27.29% to 26.25%, control kept.

Last review [02](../../archive/swarm/karla-reports/reviews/02.md) · blocked or inconclusive.

## Scoring

Pre-registered test on 124 unused BSE quick/slow pairs of the same 12 HCCI regions across 4 microscopes and 5/10/20 kV: accepted carbide-fraction MAE (pp), coverage (at least 70%), wrong accepts above 5 pp (limit at most 5%), dwell cost (M us), equal-cost random and region-exchange p over the 12 regions. Audit adds per-specimen rows, both wrong-stop denominators, IoU and a training-mean baseline.

## Data and access

HCCI SEM dataset by Bachmann et al. (2026), Zenodo 21931379, CC BY 4.0 (774 matched image/mask pairs, 12 distinct regions, 4.3 GB zip). The raw dataset is not stored here; compact predictions, the 124-pair decision trace, per-specimen tables and 6 preview thumbnails reproduce all tables without downloads.

## Reproduction

In tasks/3.19-frane/solutions/frane run `uv run reproduce.py` (about 1 s; `--plot` saves result319full.png). It verifies PLAN_sha1.txt, replays the 124 and 12 pairs against summary.json, rewrites the decision trace, per-specimen table and failure diagnostics, and asserts that numbers rebuilt from the trace equal the table. Executed notebook: notebooks/01_replay_and_audit.ipynb. Tests: `python3 -m unittest test_audit`. Earlier 12-region check: `uv run --with numpy --with scipy --with matplotlib python3 policy.py`.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.19 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Frane writes the paper prose, description and narration listed in submission/OWNER_TODO.md.
2. Pre-register and test prospectively: slow scan at 5 kV, and a BSE-vs-SE check against unanimous collapse (both found after seeing results).
3. Replace the two-parameter per-fold gate, and test on genuinely new steel specimens and alloys.

## Delivery requirements

Package in submission/ with paper, figures, OWNER_TODO.md and REVIEW.md. Video paused for team review. Nothing public or submitted.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
