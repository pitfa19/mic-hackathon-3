# 1.21 · Compare agent designs for steel segmentation

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L353-L366) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md) · [Worker brief](RESTART.md)

**In progress** · [Fabijan](../../team/FABIJAN.md) · P2 · high effort · Baseline

Compare researcher-led and agent-led development of steel phase segmentation models.

[Baseline](../../tasks/1.21-fabijan/baseline) · [Research](../../tasks/1.21-fabijan/research) · [llm-ml notes](../../shared/llm-ml/BASELINE.md)

**Local evidence** · Public steel proxy, 144 training and 20 validation images. Mean overlap rose from 0.680 for smoothed Otsu to 0.760 for gradient boosting.

Karla verified the public ZIP. On our 144/20 proxy split, smoothed Otsu reached 0.680 overlap and gradient boosting reached 0.760. Fraction error fell from 6.68 to 4.83 percentage points. The earlier U-Net’s 0.812 came from a different evaluation. Proxy-only intake and the 18-start, 100-compute-minute allocation belonged to the old run.

No independent review in this snapshot.

## Scoring

Compare overlap, phase fraction error, time, human effort and model usage on common inputs and a common starting model. Label any unavailable comparison arm or official split.

## Data and access

The SKKU brief asks for reproducible phase maps and ferrite and martensite area fractions from SEM. Its prepared DP800 benchmark has 143 training, 20 validation and seven internal-test pairs. The public Zenodo ZIP has 164 training pairs and seven testing pairs. Its own list splits the 164 into 131 and 33. The task-channel history supplied no official prepared membership. A participant’s results link cannot establish that membership.

## Reproduction

Run python3 research/public-1217/seg.py PROXY_DIRECTORY with split.json and the verified input and output folders. Only the 164 training pairs are required.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.21 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Worker running on Slavica with personal Codex Astra 6.2 High Fast. Return the first review in the approved brief.
2. Recover exact DP800 membership and report proxy results separately.
3. Run the common baseline and only authentic, attributable development arms.

## Delivery requirements

Deliver phase maps, fractions and matched development comparisons with effort and model usage.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
