# 3.6 · Estimate nanotube diameter distributions

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L688-L703) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P0 · medium effort · Replayed gain

Partly autonomous TEM agent (automatic: where to look, which close-ups, measuring, estimating; by hand: imaging settings, the 60 s) estimating a nanotube diameter distribution from simulated images (simulation only).

[Baseline](../../tasks/3.6-frane/baseline) · [Solutions](../../tasks/3.6-frane/solutions) · [Research](../../tasks/3.6-frane/research) · [sem-agents notes](../../shared/sem-agents/BASELINE.md)

**Local evidence** · Simulation only: 0.152 against 0.430 nm for the log-only rule on 25 public-replay specimens (not blind; without S15 and S24, opened earlier: 0.158 against 0.391), 19 better, 6 worse; 0.172 against 0.502 on 27 recipes. Version 2 (post hoc; safer if the 0.85 rule is in doubt): 0.169 and 0.193. Depends on the 0.85 rule; images alone: 0.551 (27 recipes).

Thin lone tubes under 1 nm are mostly missed; one specimen varies about 0.2 nm between runs; length fails. If the 0.85 rule is 10 % off, error rises 0.17 to 0.66 nm. Largest dose at one position: 88 e/Å² on average, up to 266. Earlier replays and audits by others, kept: A lognormal distribution centered on the catalyst diameter reduced mean error 24%. Image-based methods did poorly on specificity checks. One shared training image matched 24 of 25 outcomes of a stronger image control, so the apparent gain may be unrelated to the specimen. Synthetic diameter distribution error fell from 0.213 to 0.110 nm. Paired edges won four of 12 fields. Overlap drove the average gain and isolated rods were tied. Multiscale edges lost to both controls on synthetic replay. Mean diameter error was 1.240 nm against 1.166 for paired edges. Two synthetic targets repeated across panels. Independent synthetic check. The touching-rod test reduced diameter distribution error from 0.671602 to 0.442586 nm with one repeated target. A separate acquisition test reduced error from 0.719550 to 0.633768 nm against the prior. Exchanging measurements across matched recipes gave 0.738238 nm. Keep the two experiments separate. Independent synthetic check. On unequal touching rods, fitted ends gave 0.683 nm error against 0.519 nm for the prior. In a separate test, reliability fallback worsened isolated profiles at all three checkpoints. Independent synthetic check. Separate lengths reduced overall diameter error from 0.66116 to 0.36600 nm against shared lengths. Touching cases improved from 0.97418 to 0.08873 nm. Fully nested cases remained worse than the prior. Four fields reused earlier target values. In a separate acquisition comparison, weighting worsened mean error from 0.61138 to 0.65475 nm. Independent synthetic check. Symmetry filtering increased diameter error from 0.58933 to 0.59164 nm. The paired interval includes zero. Retain the fixed correction. Independent synthetic check. Separate lengths reduced error from 0.34808 to 0.32155 nm with matched initializations. Touching fields improved from 0.42243 to 0.34285 nm, with the paired interval including zero. Independent synthetic check. Short-side correction averaged 0.61761 nm error versus 0.62237 for rejection. The interval included zero. Bilateral contact and uninformative-profile checks failed.

Last review [11](../../archive/swarm/karla-reports/reviews/11.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

The scorer averages Wasserstein distance, the mean gap between matched diameter quantiles, in nanometers. Lower is better. Report time and length separately as requested in the brief.

## Data and access

Organiser's simulator and recipes (33 training, 25 public; 28 sealed tests untouched). Line 1 and images only.

## Reproduction

In tasks/3.6-frane/solutions/frane: `python3 reproduce.py` (30 s, no simulator) rebuilds tables and figures; `run_live.py` one specimen; `organiser_run.py` hidden folder.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.6 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Frane writes the paper prose and description (submission/OWNER_TODO.md).
2. Check the 0.85 rule outside the organiser's recipe generator.
3. Find thin lone tubes under 1 nm; measure length from close-ups.

## Delivery requirements

Package in solutions/frane and submission/ (two-page paper, prose slots empty). No video.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
