# 1.10 · Sample, instrument or beam?

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L173-L184) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · Unassigned · P0 · medium effort · Replayed gain

Classify the cause of image changes in a TEM sequence using the frames and acquisition metadata.

**Local evidence** · 30 labelled series, 51.2 → 58.0 verified. Guard reached 65.9 in a preliminary comparison.

Material constraints recovered three cases without losses. Guard gained one net hit over that rule but regressed on ice. Lovro reports 30/30 after tuning on the same labels, so the true test score remains open.

Last review [10](../../swarm/karla-reports/reviews/10.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Average the three-class macro-F1 across all cases and the same metric on graphene and apoferritin. Average before rounding, on a 100-point scale.

## Data and access

The TEM-view challenge 05 kit contains 90 simulated series, about 9 MB. Only 30 are labelled, with 14 contested series from two specimen groups. The other 60 labels are withheld.

## Reproduction

Use the external kit with temview/scripts/c5_probe.py on the labelled subset. Compare the two confusion matrices to review 10. The exact Guard implementation is absent from the tracked reports.

[temview code](../../temview) · [Baseline](../../temview/BASELINE.md) · [Lovro’s t1.10](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t1.10)

## Next tests after restart

1. Compare the material rule, Guard and Lovro’s thresholds on identical labelled inputs, marking tuned cases.
2. Trace sample-to-beam mistakes and lost instrument calls separately.
3. Remove each specimen group in turn and report sensitivity of both F1 components.

## Delivery requirements

Prepare one origin prediction per test series, explain the decision rules and flag uncertain cases without inferring test scores.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
