# 3.6 · Estimate nanotube diameter distributions

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L688-L703) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P0 · medium effort · Replayed gain

Estimate the distribution of nanotube diameters with as little imaging time as possible.

[Baseline](../../tasks/3.6-frane/baseline) · [Research](../../tasks/3.6-frane/research) · [sem-agents notes](../../shared/sem-agents/BASELINE.md)

**Local evidence** · Verified public diameter error 1.141 → 0.867 nm using zero images. Improved 21 of 25 cases.

A lognormal distribution centered on the catalyst diameter reduced mean error 24%. Image-based methods did poorly on specificity checks. One shared training image matched 24 of 25 outcomes of a stronger image control, so the apparent gain may be unrelated to the specimen. Synthetic diameter distribution error fell from 0.213 to 0.110 nm. Paired edges won four of 12 fields. Overlap drove the average gain and isolated rods were tied. Multiscale edges lost to both controls on synthetic replay. Mean diameter error was 1.240 nm against 1.166 for paired edges. Two synthetic targets repeated across panels. Independent synthetic check. The touching-rod test reduced diameter distribution error from 0.671602 to 0.442586 nm with one repeated target. A separate acquisition test reduced error from 0.719550 to 0.633768 nm against the prior. Exchanging measurements across matched recipes gave 0.738238 nm. Keep the two experiments separate. Independent synthetic check. On unequal touching rods, fitted ends gave 0.683 nm error against 0.519 nm for the prior. In a separate test, reliability fallback worsened isolated profiles at all three checkpoints. Independent synthetic check. Separate lengths reduced overall diameter error from 0.66116 to 0.36600 nm against shared lengths. Touching cases improved from 0.97418 to 0.08873 nm. Fully nested cases remained worse than the prior. Four fields reused earlier target values. In a separate acquisition comparison, weighting worsened mean error from 0.61138 to 0.65475 nm. Independent synthetic check. Symmetry filtering increased diameter error from 0.58933 to 0.59164 nm. The paired interval includes zero. Retain the fixed correction. Independent synthetic check. Separate lengths reduced error from 0.34808 to 0.32155 nm with matched initializations. Touching fields improved from 0.42243 to 0.34285 nm, with the paired interval including zero. Independent synthetic check. Short-side correction averaged 0.61761 nm error versus 0.62237 for rejection. The interval included zero. Bilateral contact and uninformative-profile checks failed. Independent synthetic replay. Touching error fell from 0.533638 to 0.091991 nm, indistinguishable from flank initialization at 0.094943. Separately, measuring a second height helped bilateral contacts but harmed isolated rods at every checkpoint. Two fits cut touching-rod time from 241 to 159 ms. Span took 96 ms with uncertain accuracy difference.

Last review [11](../../archive/swarm/karla-reports/reviews/11.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

The scorer averages Wasserstein distance, the mean gap between matched diameter quantiles, in nanometers. Lower is better. Report time and length separately as requested in the brief.

## Data and access

The local TEM kit lists 33 training and 25 public evaluation recipes, plus 28 sealed tests. The estimator may use only the first reactor-log line and permitted observations.

## Reproduction

Review 11 gives the matched scorer settings. The earlier tem36_example.py documents the catalyst baseline. For the zero-image comparison use the reported log spread of 0.22 and 0.4 nm floor. The full replay archive is separate.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.6 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Compare a specimen-specific image method against the same shared image at matched time.
2. Inspect the four losses by tube type and diameter before choosing a new estimator.
3. Predefine a time budget and check integrated distance and length errors on separate permitted cases.

## Delivery requirements

Provide an acquisition policy, diameter and length estimates, and time-dependent errors. The reviewed gain covers diameter priors only.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
