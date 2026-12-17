# 3.11 · Find nanoparticles and align a zone axis

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L763-L777) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · [Lovro](../../team/LOVRO.md) · P2 · high effort · Preliminary

Find a particle in the TEM simulator and save centered, focused images at the correct crystal orientation.

[Solutions](../../tasks/3.11-lovro/solutions) · [Results](../../tasks/3.11-lovro/results) · [Research](../../tasks/3.11-lovro/research) · [Lovro](../../tasks/3.11-lovro/solutions/lovro) · [mlm3-agents notes](../../shared/mlm3-agents/BASELINE.md)

**Local evidence** · Nonzero practice scores on MgO small cubes: 0.890, 0.622 and 0.536 with nano-beam zone-axis alignment. Other specimens still score zero. Earlier review: all 32 practice cases scored zero.

A fitted Laue circle in a nano-beam pattern gives the tilt error. A coarse 1° grid brings the crystal within reach, and a fixed-calibration loop converges to 0.2–2 mrad. Over 10 saved runs, 7 zeros come from orientation (40–143 mrad on cubes on lacey, Au, FeOx, the powder and one cube seed) and 3 from not finding the particle. Focus and camera never zero. Practice truth was used for scoring only. Not independently reviewed. Synthetic centre error fell from 4.836 to 0.085 mrad over 144 groups. The baseline was about twice as accurate on clean narrow arcs. The stress panel had exactly the number of true spots the trim retained. The corrected scorer measures orientation against the optical axis. Exact alignment earns full orientation credit. The factor at 3 mrad is 0.70 with no step there. Separate the ten historical practice runs with unverified scorer versions from corrected runs. Spot-centre error is a different metric. Independent local replay (synthetic diagnostic). Spot-centre error fell by a factor of 3.853. This measures a different quantity from the organizer’s zone-axis score. Independent synthetic check. Arc fitting reduced simulated spot-centre error from 30.048 to 8.130 mrad. Under this generator, equally plausible centres force at least 6.811714293 mrad of population mean error. That exceeds the tenfold target of 3.005 mrad. The bound does not apply to a single realized panel or to zone-axis alignment. Independent synthetic check. Disjoint fitting lost to arc fitting on realized spot-centre error, 6.362 versus 6.142 mrad. The population lower bound applies in expectation. Zone-axis alignment remains unmeasured. Independent synthetic check. Weighted fitting had 7.05123 mrad realized spot-centre error against 7.01674 for disjoint. Averaging the two possible tie labels reverses that order. No zone-axis inference. Independent synthetic check. Exact ties gave 6.6546 mrad centre error versus 6.6551 weighted and 6.8023 disjoint. Both intervals included zero. The 6.5754 mrad lower bound concerns the two-label average only. Independent synthetic replay. All 144 spot centers matched disjoint fitting. Removing one field reversed the apparent gain over exact ties. No zone-axis score. Synthetic replay. One of 144 groups explained the entire angular gain over disjoint spot fitting.

Last review [07](../../archive/swarm/karla-reports/reviews/07.md) · negative.

## Scoring

Average eight specimen scores. Detection, saved images, tilt, focus and camera exposure multiply together with a time penalty. Tilt errors of 10 mrad or focus errors of 100 nm already give zero.

## Data and access

The MLM3 simulator lists eight specimens and requires about 16 GB for high-resolution frames. The original example took 525 seconds per evaluation.

## Reproduction

With the twin running, solutions/lovro/t_batch.py takes sample:seed pairs and appends to logs/batch.jsonl. ana_factors.py rebuilds FACTORS.md, and za_mini.py lists the method in seven steps. A fresh simulator run requires separate approval.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.11 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Make orientation work beyond MgO small cubes, starting with cubes on lacey and the random-orientation specimens.
2. Fix particle finding on Ag nanoprisms and the powder, where the probe misses the particle.
3. Require a joint pass on centering, focus, angle and camera constraints before evaluating speed.

## Delivery requirements

Supply a vendor-API simulation entry point, saved images and per-specimen exposure and alignment evidence.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
