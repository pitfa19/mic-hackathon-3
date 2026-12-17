# 2.8 · Recover crystals from STEM

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L547-L553) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Lovro](../../team/LOVRO.md) · P2 · high effort · Baseline

Predict lattice dimensions, atom types and fractional coordinates from simulated STEM images.

[Baseline](../../tasks/2.8-lovro/baseline) · [Solutions](../../tasks/2.8-lovro/solutions) · [Data](../../tasks/2.8-lovro/data) · [Research](../../tasks/2.8-lovro/research) · [gyms-data notes](../../shared/gyms-data/BASELINE.md)

**Local evidence** · Historical lattice error 0.165 → 0.094 Å. Only 104/352 structures passed the 0.1 Å position check.

Formula-constrained retrieval improved lattice length but averaged 0.487 Å position error on 345 comparable structures. A learned ranker gained one position pass. Earlier exposure prevents a fresh validation claim. On 296 training-only queries in 185 formula groups, position failure fell from 76.35% to 65.20%. The targeted Fourier ranker alone reached 65.54%. Splitting lattice estimation mainly reduced lattice error, from 0.0978 to 0.0638 angstrom. The split excluded shared formulas. Independent local replay (training split only). Position failures fell from 185 to 173 with uncertain gain. The absolute position tolerance differs from structure matching with distance normalized by volume per atom to the one-third power. Training-only audit. Among 258 previously exposed training queries, 99 had no shortlisted structure below the 0.1 Å position threshold. All 187 nonmatches among 3,063 proposals counted as failures. This limits the current shortlist only. Training-library diagnostic. On 204 previously exposed training queries, geometry diversity left 85 failures versus 89 for set12. The paired interval reached zero. Each method had 71 species nonmatches among 2,371 options. No independent test-set claim. On 98 previously exposed training queries in 55 element sets, 50 template shortlists had no passing structure versus 52 for diversity and 54 for set12. The paired interval against diversity reached zero. All gains came on clean images. Independent synthetic replay. Protecting template choices failed 40 of 144 synthetic lists versus 39 for diversity and 43 for templates. Diversity supplied 385 passing options versus 148 for protection. The intervals include a tie. All real training groups had prior exposure. Independent synthetic replay. Passing proposals rose from 343 to 369 while coverage fell from 109 to 94 of 144 queries. Support lost 16 queries and gained one. All methods passed 56 first choices. Synthetic replay. Reserved and diverse lists covered 108 of 144 queries each. First choices were identical, with 57 passes. Ordered synthetic replay confirmed 137 swaps. Coverage fell from 106 to 105 of 144. All five methods kept the same 45 correct first choices.

Last review [09](../../archive/swarm/karla-reports/reviews/09.md) · blocked or inconclusive.

## Scoring

The earlier local diagnostic measured lattice length error and like-element position error after matching. Count species mismatches as failures. No approved independent scorer is available.

## Data and access

Both Parquet files are on Fabijan’s laptop under gyms-data/hf, and the training file matches its recorded SHA256. The release lists 3,155 training and 352 test images. Training IDs carry the chemical formula, which allows grouped splits. The test file includes answers, so only a scorer may read them. Karla verified the 112,712,527-byte training file against its published SHA256. The test file was excluded from this check.

## Reproduction

Read the aggregate comparison in gyms-data/RESULTS.md and confirm comparable counts against all 352 rows. Do not rerun historical scripts that read test answers.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 2.8 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Build a training-only development split grouped by formula so no structure family crosses the split.
2. Write a scorer for lattice error and matched position error that alone reads answer columns.
3. Compare formula-constrained retrieval with the learned ranker on the development split before predicting the 352 test images.

## Delivery requirements

The brief requires predicted structures for every test image in csv.zip format, a reproducible environment and a run script. No submission is authorized.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
