# Fabijan’s remaining 11 hackathon briefs

Fabijan authorized the always-on mini to dispatch the remaining tasks on Karla on 17 December 2026. Fabijan subsequently requested immediate dispatch of wave 1. Its three Karla workers started while 1.2 continued. Fabijan subsequently moved 1.21 and 1.25 to Slavica and assigned 2.5 there for wave 3. Each later wave waits for all work in the previous wave to finish and for Karla to be idle. The mini checks every five minutes. Task records show which workers have actually started.

Fabijan authorized two CPU tasks from wave 2 to start early. The 1.26 aggregate reporting audit and 2.1 domain-motion analysis are running on Karla. Task 2.3 stays queued for the normal release.

| Wave | Task IDs |
|---|---|
| 1 | 1.21, 1.24, 1.25 |
| 2 | 1.26, 2.1, 2.3 |
| 3 | 2.5, 2.6, 2.11 |
| 4 | 3.20, 3.22 |

| Brief | Primary question or deliverable | Prepared scope |
|---|---|---|
| [1.21](../tasks/1.21-fabijan/RESTART.md) | Compare how the development method changes steel phase segmentation | Organizer task |
| [1.24](../tasks/1.24-fabijan/RESTART.md) | Recover defect and local-background current across both fields and sweep directions | Organizer task |
| [1.25](../tasks/1.25-fabijan/RESTART.md) | Determine when direct detection works from sparse STEM observations | Organizer task |
| [1.26](../tasks/1.26-fabijan/RESTART.md) | Verify the published aggregate evidence for the viral-attachment task | Aggregate reporting QA |
| [2.1](../tasks/2.1-fabijan/RESTART.md) | Extract measurable relationships in ferroelectric domain-wall motion | Organizer task |
| [2.3](../tasks/2.3-fabijan/RESTART.md) | Infer graphene parameters and explain where the real spectra depart from theory | Organizer task |
| [2.5](../tasks/2.5-fabijan/RESTART.md) | Generate a full atomic-resolution TEM image from a specimen description | Organizer task |
| [2.6](../tasks/2.6-fabijan/RESTART.md) | Learn image descriptors that distinguish physical regimes under changed interactions | Organizer task |
| [2.11](../tasks/2.11-fabijan/RESTART.md) | Check which pooled results the published kinetics table supports | Aggregate reporting QA |
| [3.20](../tasks/3.20-fabijan/RESTART.md) | Decide when a holographic phase or gradient measurement deserves another acquisition | Organizer task |
| [3.22](../tasks/3.22-fabijan/RESTART.md) | Operate the UCF virtual TEM through its visible controls and verify a microscopy goal | Organizer task |

## Worker instructions

Use T3 with the Agent SDK and the **personal Codex** account. Run **1.21, 1.25 and 2.5 on Slavica** for its RTX A6000. Run the other eight tasks on **Karla**. Confirm that the assigned hosts have capacity before dispatch. Request **Astra 6.2, High reasoning, Fast service** for each task. Confirm the effective host, account, model, effort and service in the launch record. Each worker receives its linked brief and these shared instructions. Keep each task’s work, provenance and outputs in a separate run directory. T3 owns allocation.

Use the organizer sources and the task Slack links in each brief. Extend existing implementations when useful. For the nine scientific briefs, inventory every organizer-linked release in scope, compare available files to the published roster and record downloaded revisions, sizes, hashes, labels, splits and gaps. Collect released inputs within scope. Keep organizer-held answers blind. Distinguish an official simulator or a published simulation dataset from team-generated stand-ins. Tasks 1.26 and 2.11 use only catalogue metadata, printed aggregate reports and arithmetic fixtures under their respective briefs.

Load be-delusional and Hillclimb in each worker and reviewer brief. Target the largest observed failure on the organizer’s measure, compare candidates to a fixed baseline, and use `hillclimb verify` for runnable local scores. If a verifier is unavailable, state what an executable, falsifiable check actually tests. Record honest negative results. Independently replay frozen outputs on untouched cases where available and name any prior exposure. Separate official scores from private replays. Preserve experimental inputs off Git and keep original artifacts and history intact.

Send Fabijan the first review specified for each task as soon as the evidence is ready, then continue. Historical run limits, score cutoffs, restrictions on tools and synthetic-only protocols are recorded for context. The briefs introduce no attempt, time or spending allocation. External submissions and outreach remain with Fabijan. Record the links to results, the inputs actually used, unresolved questions and any returned reviews on the task board.

[Owner board](../team/FABIJAN.md) · [Organizer problem board](https://miro.com/app/board/uXjVH5mMH78=/?share_link_id=878404743989)
