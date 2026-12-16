# 3.18 · AtomFab fabrication policy

[All tasks](../../README.md) · [Organizer brief](https://github.com/pitfa19/mic-hackathon-3/blob/ac4cb489bc9821a829febac1a54ca8b8f413fc85/_brief/problems.md#L865-L879) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)

**Paused** · Unassigned · P0 · medium effort · Preliminary

Construct a chosen silicon pattern in simulated graphene reliably with low exposure and damage.

**Local evidence** · Lovro’s fenced hexagon 176/200 vs graph planner 166/200 and greedy 136/200 on paired simulations

Lovro reports 190/200 trimer and 189/200 hexagon completions. His planner learns a rejection rate and ignores the reward, so clarify how it satisfies the reinforcement learning requirement. A separate local exposure policy trailed the planner 41/48 to 43/48.

Last review [20](../../swarm/karla-reports/reviews/20.md) · negative.

## Scoring

Compare exact target completion, occupancy, damage, beam exposure and actions on paired trials. The brief leaves the target to the team.

## Data and access

AtomFab Gym and the starter notebook use simulated structures. Lovro’s branch contains separate archives for each target.

## Reproduction

Check the target and seed in Lovro’s t3.18 README and executed notebooks. For the main branch compare p8_atom.py rows at seed 845319 in swarm/results.jsonl. Keep these 16 trials separate from Lovro’s 200.

[gyms-data code](../../gyms-data) · [Baseline](../../gyms-data/BASELINE.md) · [Lovro’s t3.18](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t3.18)

## Next tests after restart

1. Compare exposure and damage on identical paired targets.
2. Separate the contribution of the learned rejection rate from planning alone.
3. Check whether a reward-trained agent improves on the planner under the same interaction cap.

## Delivery requirements

Package a policy, executed notebook, target design and comparisons of rewards, reliability and cost. Clarify the role of learning.

[Open result history](RESULTS.md) · [Edit task record](task.json)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
