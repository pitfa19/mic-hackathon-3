# 3.13 · Reusable microscopy skills

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L795-L808) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P0 · medium effort · Replayed gain

Build a factory that produces five standalone Python skills for a simulated TEM.

[Solutions](../../tasks/3.13-frane/solutions) · [Results](../../tasks/3.13-frane/results) · [Research](../../tasks/3.13-frane/research) · [Frane](../../tasks/3.13-frane/solutions/frane) · [Lovro](../../tasks/3.13-frane/solutions/lovro) · [mlm3-agents notes](../../shared/mlm3-agents/BASELINE.md)

**Local evidence** · Simulator only. Submitted skills 0.942, 25 of 25 runs on seeds 701–705, counting 14 of 14 on 701–714, organisers’ scorer. Three of five skills are the factory’s alone; an outside AI agent changed find_particles and rewrote raster_count.

Limits: lacey carbon 0 of 6, no tiling and stitching, fitted size factors and contrast limit. A colleague’s recipe was in one work order; three label lines were by hand. Older versions, never quoted as submitted: stored camera axes 25/25 and 0.946 (seeds 601–605), 36/36 on 401–428 (factory 19/36); first factory run 0.905 (seeds 1–3), 0.934 (201–210). Earlier records, kept: that run missed one of ten new seeds each for particle detection and raster counting. Earlier autofocus stayed faster on extra seeds but one fewer pass reversed the score gain (earlier method only). The example scored 0.193 on its own seeds. On synthetic one-pixel artifacts, clipping cut failures from 43 to one in 160 scenes and neighbor support from 76 to zero in 320; only overcounts failed; localization errors and larger artifacts untested. Fallback cut failures from 142 to 55 in 400 scenes, all overcounts on adjacent bright artifacts. The public harness averages all five tasks even for a subset, scores missing skills zero, passes an empty result after an exception and has no explicit timeout. Independent local replay (reversal, variable backlash): state reset rescued 40 cases, broke 45; timed deficit 0.135136 to 0.138392; the 30-second limit belongs to this fixture. Independent synthetic checks: ring cut overcounts 42 to 23 but raised undercounts 14 to 25 and missed particles 818 to 821 (withhold). Two-peak fit: 24 failures of 400 against 50 (ring) and 72 (fallback), undercounts 21 against 13 (withhold). Joint: failures 24 to 22 of 400 (interval −1.75 to +0.50 points), undercounts 17 to 19, failing the guard. Outer filter: 20 to 14 versus supported, undercounts 13 against 11, failing the safeguard. Excluding peak centers: failures 13 to 16 of 400 (removed ten extras, 15 true matches). Replay 18 against 16 for full; opposite views added two close-pair undercounts, missed close particles 280 to 316. Anchoring: failures 17 to 30 of 400, all 14 new ones close pairs, one recovered. Review 125 found four more missed peaks without new undercount cases.

Last review [01](../../archive/swarm/karla-reports/reviews/01.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

The harness divides each skill’s pass rate by 1 + mean seconds / 300 and averages all five. Missing skills score zero. Runtime skills cannot use an LLM or hidden truth.

## Data and access

MLM3 TEM twin from EDMORE, the five submitted skills, factory logs, raw runs and checksums, all in solutions/frane. Development used seeds 101–104 and 301–324.

## Reproduction

In tasks/3.13-frane/solutions/frane run shasum -a 256 -c SHA256SUMS and python3 -m unittest discover -s tests, which need no simulator. Its README.md has the simulator commands.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.13 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Compare a factory-only find_particles and raster_count with the submitted two under one preset rule (plan in PLAN_FACTORY_RERUN.md).
2. Compare with Lovro’s skills on matched compute and seeds, including the two changed skills.
3. Test lacey carbon and add tiling and stitching to raster_count.

## Delivery requirements

Package, paper and OWNER_TODO are in tasks/3.13-frane/submission. Five runtime files, the loop, prompts, logs and label changes are in solutions/frane; Lovro’s and P2’s work stays in solutions and is credited.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
