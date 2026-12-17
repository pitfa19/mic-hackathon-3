# 3.6 · Estimate nanotube diameter distributions

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L688-L703) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P0 · medium effort · Preliminary

Autonomous TEM agent that images each specimen in the organiser's simulator and estimates its nanotube diameter distribution with little microscope time (simulation only).

[Baseline](../../tasks/3.6-frane/baseline) · [Solutions](../../tasks/3.6-frane/solutions) · [Research](../../tasks/3.6-frane/research) · [sem-agents notes](../../shared/sem-agents/BASELINE.md)

**Local evidence** · Simulation only: 0.152 against 0.430 nm for the reactor-log-only rule on 25 public-replay specimens (not blind; S15 and S24 were opened earlier, without them 0.158 against 0.391), 19 better and 6 worse; 0.172 against 0.502 on 27 test recipes. Depends on the 0.85 rule.

Simulation only. Thin lone tubes under 1 nm are mostly missed; one specimen varies by about 0.2 nm between runs; length fails its limit; imaging settings were fixed by hand; version 2 (tolerates a wrong 0.85 rule) used a limit doubled after a failed first choice. If the rule is 10 % off, error rises from 0.17 to 0.66 nm (version 2: 0.43). Electron dose per specimen in 60 s: 88 e/Å² at most at one position on average, about 4.8e11 electrons. Earlier replays and audits by others, kept: A lognormal distribution centered on the catalyst diameter reduced mean error 24%. Image-based methods did poorly on specificity checks. One shared training image matched 24 of 25 outcomes of a stronger image control, so the apparent gain may be unrelated to the specimen. Synthetic diameter distribution error fell from 0.213 to 0.110 nm. Paired edges won four of 12 fields. Overlap drove the average gain and isolated rods were tied. Multiscale edges lost to both controls on synthetic replay. Mean diameter error was 1.240 nm against 1.166 for paired edges. Two synthetic targets repeated across panels. Independent synthetic check. The touching-rod test reduced diameter distribution error from 0.671602 to 0.442586 nm with one repeated target. A separate acquisition test reduced error from 0.719550 to 0.633768 nm against the prior. Exchanging measurements across matched recipes gave 0.738238 nm. Keep the two experiments separate. Independent synthetic check. On unequal touching rods, fitted ends gave 0.683 nm error against 0.519 nm for the prior. In a separate test, reliability fallback worsened isolated profiles at all three checkpoints. Independent synthetic check. Separate lengths reduced overall diameter error from 0.66116 to 0.36600 nm against shared lengths. Touching cases improved from 0.97418 to 0.08873 nm. Fully nested cases remained worse than the prior. Four fields reused earlier target values. In a separate acquisition comparison, weighting worsened mean error from 0.61138 to 0.65475 nm. Independent synthetic check. Symmetry filtering increased diameter error from 0.58933 to 0.59164 nm. The paired interval includes zero. Retain the fixed correction. Independent synthetic check. Separate lengths reduced error from 0.34808 to 0.32155 nm with matched initializations. Touching fields improved from 0.42243 to 0.34285 nm, with the paired interval including zero. Independent synthetic check. Short-side correction averaged 0.61761 nm error versus 0.62237 for rejection. The interval included zero. Bilateral contact and uninformative-profile checks failed.

Last review [11](../../archive/swarm/karla-reports/reviews/11.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

The scorer averages Wasserstein distance, the mean gap between matched diameter quantiles, in nanometers. Lower is better. Report time and length separately as requested in the brief.

## Data and access

Organiser's simulator and recipes (33 training, 25 public evaluation, 28 sealed tests never touched). The estimate reads only the first reactor-log line and images. Small saved run files are in solutions/frane/data; no raw simulator output.

## Reproduction

In tasks/3.6-frane/solutions/frane run `python3 reproduce.py` (about 30 s, no simulator; rebuilds every table and figure). `run_live.py` runs the agent on one training specimen with the simulator; `organiser_run.py` is for the organiser's hidden folder. 15 unit tests; executed notebook; export in ~/mic-agents/export36.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.6 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Frane writes the paper prose and description listed in submission/OWNER_TODO.md.
2. Check the 0.85 rule on specimens that do not come from the organiser's recipe generator, or learn the main diameter from images.
3. Find thin lone tubes under 1 nm with a higher-dose survey, and measure length from close-ups instead of survey lines.

## Delivery requirements

Package in solutions/frane and submission/ (two-page paper, prose slots empty). Nothing public, no video.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
