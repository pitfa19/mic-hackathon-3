# Machine Learning for Microscopy · Graz 2026

Our team worked on 62 challenges at the third Machine Learning for Microscopy Hackathon. We reconstruct and measure microscope images, test physical models and build agents that operate virtual instruments.

[All tasks](tasks/) · [Reproduction audit](REPRODUCIBILITY.md) · [Submission guide](SUBMISSION.md) · [Team](TEAM.md)

## Find a project

- [Data analysis & reconstruction](tasks/README.md#track-1) · 1.1 to 1.26
- [Physics discovery](tasks/README.md#track-2) · 2.1 to 2.11
- [Active experiment](tasks/README.md#track-3) · 3.1 to 3.25

Each numbered folder contains the task brief, scoring rule, data requirements and reproduction notes. Its `RESULTS.md` links the evidence. Start with [aspirin diffraction](tasks/1.1/), [graphene spectra](tasks/2.3/) or [virtual microscope control](tasks/3.22/).

[Fabijan](team/FABIJAN.md) · [Frane](team/FRANE.md) · [Lovro](team/LOVRO.md)

![Team 42 done, 0 in progress, 14 reviewed, 1 open, 5 waiting. Fabijan 22 done, 0 in progress, 0 reviewed, 0 open, 0 waiting. Frane 20 done, 0 in progress, 0 reviewed, 0 open, 0 waiting. Lovro 0 done, 0 in progress, 14 reviewed, 1 open, 5 waiting](team/progress.svg)

**Done** means Tally confirmed receipt and the team logged it here. Reviewed includes completed work with no receipt logged here. The organizers decide eligibility for late entries.

**Tally submissions confirmed · Do not resubmit** · [1.1](tasks/1.1/submission/submission.json) · [1.2](tasks/1.2/submission/submission.json) · [1.4](tasks/1.4/submission/submission.json) · [1.5](tasks/1.5/submission/submission.json) · [1.6](tasks/1.6/submission/submission.json) · [1.7](tasks/1.7/submission/submission.json) · [1.8](tasks/1.8/submission/submission.json) · [1.11](tasks/1.11/submission/submission.json) · [1.12](tasks/1.12/submission/submission.json) · [1.13](tasks/1.13/submission/submission.json) · [1.14](tasks/1.14/submission/submission.json) · [1.15](tasks/1.15/submission/submission.json) · [1.16](tasks/1.16/submission/submission.json) · [1.17](tasks/1.17/submission/submission.json) · [1.18](tasks/1.18/submission/submission.json) · [1.19](tasks/1.19/submission/submission.json) · [1.20](tasks/1.20/submission/submission.json) · [1.21](tasks/1.21/submission/submission.json) · [1.22](tasks/1.22/submission/submission.json) · [1.23](tasks/1.23/submission/submission.json) · [1.24](tasks/1.24/submission/submission.json) · [1.25](tasks/1.25/submission/submission.json) · [1.26](tasks/1.26/submission/submission.json) · [2.1](tasks/2.1/submission/submission.json) · [2.3](tasks/2.3/submission/submission.json) · [2.5](tasks/2.5/submission/submission.json) · [2.6](tasks/2.6/submission/submission.json) · [2.7](tasks/2.7/submission/submission.json) · [2.9](tasks/2.9/submission/submission.json) · [2.10](tasks/2.10/submission/submission.json) · [2.11](tasks/2.11/submission/submission.json) · [3.5](tasks/3.5/submission/submission.json) · [3.6](tasks/3.6/submission/submission.json) · [3.10](tasks/3.10/submission/submission.json) · [3.12](tasks/3.12/submission/submission.json) · [3.13](tasks/3.13/submission/submission.json) · [3.15](tasks/3.15/submission/submission.json) · [3.16](tasks/3.16/submission/submission.json) · [3.17](tasks/3.17/submission/submission.json) · [3.19](tasks/3.19/submission/submission.json) · [3.20](tasks/3.20/submission/submission.json) · [3.22](tasks/3.22/submission/submission.json)

[Submission log and dates](SUBMISSION.md#confirmed-submissions)

## Reproduce a result

Use Python 3.10 or later at the repository root. The first command shows five comparisons. The second checks all 22 of Fabijan’s recorded results and Frane’s 20 packaged replays offline, with a separate summary for each. `--frane` runs only Frane’s packs. The third replays Lovro’s focus and corrector scores.

```sh
python3 -B tools/reproduce.py 1.1 1.8 1.2 2.3 3.22 --details
python3 -B tools/reproduce.py --all
python3 -B tasks/3.8/research/replay-1217/check.py
```

Check the [task-by-task audit](REPRODUCIBILITY.md) before attempting a full run. Some experiments need separate data, weights, simulator versions or run packages. The [source guide](SOURCES.md) explains older paths and the archive.

## Submit a challenge

Send one entry per team per challenge by **18 December 2026, 05:59 Zagreb time**. Include the exact code revision with a README, a one- or two-page PDF and a roughly two-minute video. Google Drive is allowed. Share the individual video file with anyone who has the link as a viewer. Test all three links signed out.

Open the [form and submission checklist](SUBMISSION.md) for the fields, extra portals and task-specific files. Keep the confirmation ID for each entry.

[Organizer briefs](shared/brief/problems.md) · [Shared baselines](shared/) · [Editing and checks](TEAM.md#editing-and-checks)

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
