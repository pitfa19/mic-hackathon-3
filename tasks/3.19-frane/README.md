# 3.19 · When to stop SEM imaging

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L881-L895) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P0 · medium effort · Preliminary

Estimate carbide area fraction from quick/slow SEM pairs and decide whether to accept, take a slow scan, or abstain.

[Solutions](../../tasks/3.19-frane/solutions) · [Research](../../tasks/3.19-frane/research) · [Frane](../../tasks/3.19-frane/solutions/frane) · [dl4em notes](../../shared/dl4em/BASELINE.md)

**Local evidence** · On 124 unused BSE pairs of the same 12 regions: frozen rule cuts error from 5.12 to 3.32 pp at 75% answered (cost 5.11 vs 12.26 M us for always slow; beats random p=0.037), but 18% wrong accepts (17/93) FAILS our 5% safety limit (12/17 at 5 kV). Earlier 12-region Helios NanoLab 10 kV check: 1.68 pp, 10/12 answered, 0 wrong of 10.

All 774 image/mask pairs in Zenodo 21931379 share 12 masks of the same 12 regions (3 states of one HCCI alloy), so this tests new microscopes, voltages and detectors, NOT new samples. Frozen rule passed coverage (75%, CI 54-94%) and beat equal-cost random (4.78 pp, diff -1.46 pp, CI -2.88 to -0.34, region-exchange p=0.037; within-state -1.24 pp), at under half the cost of always slow (5.11 vs 12.26 M us, always slow MAE 2.83 pp, 17% wrong). Safety FAILED: 17 of 93 accepted (18%, CI 9-29%) exceeded 5 pp error (16/17 accepted straight from quick image; 12/17 at 5 kV; 8/17 on VEGA3). Post-hoc, excluding 5 kV and VEGA3 left 2/44 wrong (5%, 1.82 pp). Familiarity (S7) barely hit AUC 0.71 for quick error above 3 pp (p=0.008), fell to 0.62 without the 3 regions that inspired it (disagreement 0.81), scored 0.60 for errors above 5 pp, missed 5 kV, and failed to help the rule (version F unchanged; version C cut coverage to 60%, raised cost 32% and wrong share to 20%). Reference masks were not systematically too wide (mean -2.82 pp, 2/12 positive). Exploratory SE (128 pairs): 1.58 pp, 69% answered, 3/88 wrong; InLens (105 pairs): 3.48 pp, 11/71 wrong. Earlier 12-region Helios NanoLab 10 kV check (next to this): 1.68 pp state-avg, 10/12 accepted, 0 wrong, cost 3.91 vs 10.91 M us (starter baselines 14.26-20.97 pp).

Last review [02](../../archive/swarm/karla-reports/reviews/02.md) · blocked or inconclusive.

## Scoring

Pre-registered test on 124 unused BSE quick/slow pairs of the same 12 HCCI regions across 4 microscopes and 5/10/20 kV: accepted carbide-fraction MAE (pp), coverage (at least 70%), wrong accepts above 5 pp (limit at most 5%), dwell cost (M us), and equal-cost random + region-exchange p over the 12 regions.

## Data and access

HCCI SEM dataset by Bachmann et al. (2026), Zenodo 21931379, CC BY 4.0 (774 matched image/mask pairs, 12 distinct regions, 4.3 GB zip). The raw dataset is not stored here; stored compact predictions (per_image.json, summary.json) and 6 preview 150x150 thumbnails reproduce all tables without downloads.

## Reproduction

In tasks/3.19-frane/solutions/frane run `uv run reproduce.py` (about 1 s; add `--plot` for result319full.png). It verifies PLAN_sha1.txt and replays all 124 unused BSE pairs and the 12 known pairs from full_test/results/per_image.json against summary.json. Run `uv run --with numpy --with scipy --with matplotlib python3 policy.py` for the earlier 12-region check.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.19 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Frane writes the paper prose, description and narration listed in submission/OWNER_TODO.md.
2. Always require the slow scan (or abstain) at 5 kV and outside trained microscope/voltage metadata.
3. Test the frozen segmenters and stopping rule on genuinely new steel specimens and alloys.

## Delivery requirements

Package in submission/ with paper, figures, OWNER_TODO.md and REVIEW.md. Video paused for team review. Nothing is public and nothing has been submitted.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
