# 3.9 · Audit TEM-view physics

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L731-L741) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · Unassigned · P1 · medium effort · Negative

Demonstrate a reproducible physical discrepancy and quantify its impact on a measurement.

**Local evidence** · No defocus discrepancy in 12 comparisons. Global intensity cancellation reproduced separately.

The original defocus hypothesis failed. A follow-up reproduced Lovro’s finding that doubling the whole specimen can leave normalized output unchanged. Within-image contrast survived, and equal columns differed by 8.21%, exceeding the 5% control limit.

Last review [32](../../swarm/karla-reports/reviews/32.md) · negative.

## Scoring

An expert jury assesses significance, evidence and reproducibility. The defocus check measures discrepancies in Fourier sampling bins. No numeric jury score exists.

## Data and access

The offline TEM-view revision 54f8bba and organizer kit supplied synthetic images in arbitrary units. Independent physical calibration is absent.

## Reproduction

Review 32 records the defocus sweep. The second experiment lists the matched uniform and variable-thickness contrasts. Compare the equal-column control first, then inspect the position sensitivity bound in the third report.

[temview code](../../temview) · [Baseline](../../temview/BASELINE.md) · [Lovro’s t3.9](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t3.9)

## Next tests after restart

1. Separate global normalization from within-image contrast in the evidence table.
2. Compare equal-thickness controls at swapped positions under a frozen protocol.
3. Quantify physical bias against an independent reference and record the extra acquisition cost.

## Delivery requirements

Prepare a jury report crediting the prior result and documenting the reference, uncertainty, controls and reproducible discrepancy.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
