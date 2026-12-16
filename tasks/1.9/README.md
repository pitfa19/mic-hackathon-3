# 1.9 · TEM focus and diffraction

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L160-L171) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · Unassigned · P1 · medium effort · Preliminary

Estimate defocus and astigmatism from TEM images and identify specimens and lattice parameters from diffraction.

**Local evidence** · 82.7 → 84.8 combined on 64 locally simulated cases. All 92 organizer cases remain unscored.

Quadratic peak refinement raised diffraction from 81.7 to 85.9 with optics fixed at 83.6. One noise-free gold pattern explains most of the gain. Three of six geometry averages worsened. Lovro reports stronger optics on separate synthetic panels.

No independent review in this snapshot.

## Scoring

The scorer combines optics and diffraction. Optics tolerances are 5 nm defocus, 3 nm astigmatism and 10° axis. Diffraction rewards specimen identity and lattice accuracy at 0.02 Å scale.

## Data and access

The 8.6 MB release has 60 optics images and 32 diffraction cases. Organizers retain TRUTH.csv. The local comparison uses 40 optics cases and 24 diffraction patterns with assumed lattice values.

## Reproduction

Given saved local outputs, use python3 repo/challenges/03-analysis-ground-truth/score_analysis.py c3_local/predictions.csv c3_local/truth.csv --by-dose c3_local/cases.csv from temview. The external kit and local truth are required.

[temview code](../../temview) · [Baseline](../../temview/BASELINE.md) · [Lovro’s t1.9](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t1.9)

## Next tests after restart

1. Compare optics fitters on identical saved synthetic cases by dose.
2. Remove each diffraction geometry in turn and check whether the gain depends on gold.
3. Validate all 92 prediction rows and units offline, keeping the organizer score unknown.

## Delivery requirements

Prepare the prediction CSV for both parts and a dose breakdown. Keep synthetic scores separate from the organizer test.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
