# 3.13 · Reusable microscopy skills

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L795-L808) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**In progress** · [Frane](../../team/FRANE.md) · P0 · medium effort · Replayed gain

Build a factory that produces five standalone Python skills for a simulated TEM.

[Solutions](../../tasks/3.13-frane/solutions) · [Results](../../tasks/3.13-frane/results) · [Research](../../tasks/3.13-frane/research) · [Frane](../../tasks/3.13-frane/solutions/frane) · [Lovro](../../tasks/3.13-frane/solutions/lovro) · [mlm3-agents notes](../../shared/mlm3-agents/BASELINE.md)

**Local evidence** · Frane 0.934 on seeds 201–210 (48/50), 0.905 on 1–3. Earlier speed gain independently replayed.

Frane’s logs supersede the general F1 progress note. Particle detection and raster counting each missed one of ten new seeds. Earlier autofocus stayed faster on extra seeds but one fewer pass reversed the score gain. That independent replay covers only the earlier method. The example scored 0.193 on its own seeds. On synthetic one-pixel artifacts, clipping cut failures from 43 to one in 160 scenes. Neighbor support cut failures from 76 to zero in 320 mixed scenes. Only overcounts failed. These cases do not test localization errors or larger artifacts. Synthetic fallback reduced failures from 142 to 55 across 400 scenes. All 55 remaining failures were overcounts on adjacent bright artifacts. The public harness averages all five tasks even when a subset is requested. Missing skills count as zero. A run exception passes an empty result to the checker. The evaluate function has no explicit timeout. Independent local replay (Synthetic reversal and variable backlash). State reset rescued 40 cases and broke 45. The timed deficit increased from 0.135136 to 0.138392. The 30-second limit belongs to this fixture. Independent synthetic check. A surrounding ring cut overcounts from 42 to 23 but raised undercounts from 14 to 25 and missed particles from 818 to 821. Withhold it. Independent synthetic check. Fitting two peaks reduced failures to 24 of 400 against 50 for ring filtering and 72 for fallback. Undercounts rose to 21 against 13 for fallback. Withhold the fit. Independent synthetic check. Joint failures fell from 24 to 22 in 400 scenes. The paired 95% interval for the change spanned −1.75 to +0.50 percentage points. Undercounts rose from 17 to 19, failing the guard. Independent synthetic check. Outer filtering reduced joint failures from 20 to 14 in 400 scenes versus supported, with one overcount each. It had 13 undercounts versus 11 for fallback, failing the count safeguard. Excluding peak centers raised synthetic failures from 13 to 16/400 through close-pair undercounts, removing ten extras and 15 true matches. Synthetic replay had 18 failures in 400 versus 16 for full. Opposite views added two close-pair undercounts and repaired none. Missed close particles rose from 280 to 316. Synthetic anchoring raised failures from 17 to 30/400. All 14 new failures involved close pairs. One case recovered. Review 125 found four more missed peaks without new undercount cases.

Last review [01](../../archive/swarm/karla-reports/reviews/01.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

The harness divides each skill’s pass rate by 1 + mean seconds / 300 and averages all five. Missing skills score zero. Runtime skills cannot use an LLM or hidden truth.

## Data and access

MLM3 TEM twin and the five factory313 skills. Development used seeds 101–104. Both evaluation logs are tracked.

## Reproduction

Check default_seeds.txt and heldout_201_210.txt against the five skill rows. The recorded local command from MLM3_Challenges with the twin running is python3 -m mlm3.skills ../agents-f1/factory313/skills --port 7531 --seeds 10 --first-seed 201.

Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) with `python3 tools/prepare.py 3.13 /absolute/new/folder`. External inputs are separate.

## Next tests after restart

1. Separate missed particle detections from counting errors.
2. Compare with Lovro’s skills on matched compute and seeds.
3. Check timing sensitivity and forbidden calls in the frozen runtime files.

## Delivery requirements

Bundle five runtime files, the generating loop, prompts, logs and manual label changes. Document contributions from P2 and Lovro.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
