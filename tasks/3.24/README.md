# 3.24 · SEM resolution, sampling and dose

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L965-L977) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · Unassigned · P0 · low effort · Replayed gain

Produce one correctly resolved and sampled gold-on-carbon image per virtual SEM condition as quickly as possible.

**Local evidence** · Lovro reports 36/36 passes at 0.933. Independent replay of an earlier policy scored 0.777 on 30/30.

The earlier single estimate beat the example on all ten additional seed groups. Repeating uncertain estimates added time. Lovro’s three-condition score uses different practice seeds. A matched comparison must charge both preliminary images and the final scan.

Last review [07](../../swarm/karla-reports/reviews/07.md) · local gain. Credit applies only to the replayed comparison.

## Scoring

Passing images score 1 / (1 + simulated seconds / 60). Failures score zero. Probe diameter must meet target, pixel size must lie between one third and one half of target, and contrast-to-noise must reach five.

## Data and access

GeminiSEM S1 practice conditions cover 2, 4 and 10 nm targets. Review 07 covers seeds 3 and 71–80. Lovro reports seeds 1–12.

## Reproduction

Use review 07 for the independent single-estimate comparison. In Lovro’s t3.24 branch compare the three task groups in eval_S1-a_S1-b_S1-c.json, retaining failures in the denominator.

[mlm3-physics code](../../mlm3-physics) · [Baseline](../../mlm3-physics/BASELINE.md) · [Lovro’s t3.24](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t3.24)

## Next tests after restart

1. Recompute pass and time contributions for each condition.
2. Compare search and final acquisition time on matched practice groups.
3. Check allowed readbacks and worst-case resolution, sampling and contrast margins.

## Delivery requirements

Package the image-only tool with permitted probe-current readback and condition-level timing evidence. Document failures and keep secret seeds untouched.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
