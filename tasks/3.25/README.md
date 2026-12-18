# 3.25 · SEM autofocus and astigmatism

[All tasks](../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L979-L991) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Lovro](../../team/LOVRO.md) · P1 · high effort · Preliminary

Find the expert focus and astigmatism settings in few observations across different specimens.

[Baseline](../../tasks/3.25/baseline) · [Solutions](../../tasks/3.25/solutions) · [Data](../../tasks/3.25/data) · [Research](../../tasks/3.25/research) · [gyms-data notes](../../shared/gyms-data/BASELINE.md)

**Local evidence** · Whole-frame selection 144/512 vs 138 matched stops, with worse distance. Pretrained 503/512 in sample. Lovro reports GP-UCB search stopping exactly at the optimum in 329/512 episodes against 129/512 for hill climbing, on four held-out 7³ volumes. Most failures never visit the optimum.

Whole-frame ranking found every optimum already visited, yet lost on terminal distance. Central ranking scored 113 against the historical hill baseline of 129. The pretrained controller saw all 40 volumes during training. Synthetic autofocus score rose from 0.601 to 0.724 but seven of 28 volumes regressed. Removing the gain adjustment scored 0.780. Keep the control under the frozen rule. Independent local replay (synthetic diagnostic). Cautious focusing gained 28 stops overall but lost eight on one volume. Keep the control. Independent synthetic check. Texture selection reduced hits from 640 to 513 of 756 and introduced two volume exits. Retain the cautious method. Independent synthetic check. Curvature guidance increased hits from 563 to 607 of 756 against cautious search. It regressed on two of 42 volumes despite zero exits. Independent synthetic check. Tie breaking raised exact hits from 583 to 620 of 756 versus cautious, with no exits. Four volumes lost hits, violating the per-volume requirement. Independent synthetic replay. Exact stops rose by 15 against cautious to 574 of 756. One volume regressed. Of 182 misses, 160 never visited the correct position. Boundary checks avoided exits but lost hits on 26 of 42 volumes against cautious search. Neighbor slope gave 530 exact stops versus 597 with cautious. Zero exits did not compensate for fewer stripe visits.

Last review [12](../../archive/swarm/karla-reports/reviews/12.md) · blocked or inconclusive.

## Scoring

Measure exact stops, mean steps and terminal distance under a fixed observation limit. Hold entire volumes out of training for a generalization test.

## Data and access

SEM-FASTGym V1.0 totals 25,346 images in a 2.69 GB archive. The replay covers 1,372 frames from volumes 01, 02, 05 and 09 only.

## Reproduction

[Checkout requirements](../../REPRODUCIBILITY.md#task-3-25) · [Submission checklist](../../SUBMISSION.md)

Check the 128 starts per volume in the second experiment against the historical sem_bench.py protocol, seed 0, cap 50 and margin two. The original frames are required for an exact replay.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.25 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Separate failure to visit the optimum from failure to stop there.
2. Compare exploration under equal observation counts while accounting for physical step sizes.
3. Report per-volume distance effects and reserve unseen specimens for final validation.

## Delivery requirements

Provide a runnable offline controller, volume-level splits and error versus step counts. Disclose training overlap and limits on unseen-material claims.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
