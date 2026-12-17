# 1.2 · Fill missing scan lines

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L16-L34) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Fabijan](../../team/FABIJAN.md) · P0 · medium effort · Replayed gain

Reconstruct skipped microscope lines, estimate uncertainty and predict where the next frame needs measurements.

[Baseline](../../tasks/1.2-fabijan/baseline) · [Solutions](../../tasks/1.2-fabijan/solutions) · [Results](../../tasks/1.2-fabijan/results) · [Data](../../tasks/1.2-fabijan/data) · [Research](../../tasks/1.2-fabijan/research) · [recon-a notes](../../shared/recon-a/BASELINE.md)

**Local evidence** · 25% missing rows, 41.31 → 41.71 dB on 24 SICM frames. Texture fidelity fell.

Two-scale lag estimation with thinned training took 345 and 334 ms including calibration on synthetic long gaps. A faster version took 260 and 248 ms but failed error and interval checks. Neither met the full 250 ms rule. Horizontal smoothing improved PSNR on all 24 frames but worsened spectrum error on every frame at both dropout rates. Eighteen frames share one series. The separate 39.70 dB baseline used another draw. Regression alone gave lower loss on 14 of 16 fresh synthetic fields, averaging 0.001136 versus 0.001244 for coherent reconstruction. The third comparator failed verification after saving its rows. Independent synthetic check. Ridge reduced pooled error by 11.52% against coherent reconstruction and won 15 of 16 scenes. Independent synthetic check. Direction-specific calibration reduced the mean coverage gap from 3.21% to 2.05% with identical predictions. Earlier verification failed on start 506. Saved measurements were independently checked without repeating that start. Independent synthetic check. Lag correction increased normalized squared error at both missing-row rates. Every reversing scene worsened. All 16 zero-lag predictions matched parity. Independent synthetic check. Direct sampling lowered normalized error by 4.39% versus strata. It won all eight reversing scenes at both rates. The comparison with the original ridge control remains open. A saved audit matched 12 receipts and 48 input hashes on exposed synthetic panels. Direct reduced error against ridge by 47.7%, 52.2% and 53.3%. Missing prediction and interval arrays prevented pixel-level verification. Synthetic replay. Direct reduced missing-pixel mean squared error by 4.13% against strata. All eight reversing scenes improved. Review 121 found 1.6% lower error than strata, but 445 ms including calibration exceeded the 250 ms budget.

Last review [01](../../archive/swarm/karla-reports/reviews/01.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Measure error, peak signal-to-noise ratio (PSNR), structural similarity and correlation on missing pixels. Preserve measured pixels and check calibration, texture and scan cost.

## Data and access

Zenodo 24306933 contains 590 SICM images in a 44.4 MB archive. Use the tracked split for the 24 aliases. No STEM data in this record.

## Reproduction

Restore the split12.json aliases in recon-a/run12/clean. Use the starter kit seed 0 masks at 25% and 50%, then run python3 scripts/inpaint12.py run12/scar25 run12/recon25 from recon-a in a fresh copy. This reproduces the baseline only. Review 01 records the smoothing comparison.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 1.2 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Compare directional interpolation with and without spectral correction at the same measured pixels.
2. Report paired PSNR and spectrum error at both rates with one series removed at a time.
3. Check uncertainty coverage and next-frame skip decisions by sequence at equal line counts.

## Delivery requirements

Package the reconstruction, uncertainty maps, a next-frame policy and comparisons across masks and sampling rates. Separate SICM results from any STEM claim.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
