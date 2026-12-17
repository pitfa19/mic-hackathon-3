# Team split

[All tasks](README.md) · [Code and archives](SOURCES.md)

The initial split assigned 20 tasks per person. The two safety holds stay unassigned. Ownership covers planning and handoff, with the run still paused. Frane retains his reservation on 1.11.

| Worklist | Total | In scope | In scope without a recorded blocker | P0 | Deferred, reserved or held | Effort in scope (low / medium / high / unknown) |
|---|---:|---:|---:|---:|---:|---|
| [Fabijan](team/FABIJAN.md) | 20 | 18 | 18 | 5 | 2 | 0 / 8 / 9 / 1 |
| [Frane](team/FRANE.md) | 20 | 16 | 15 | 5 | 4 | 0 / 9 / 7 / 0 |
| [Lovro](team/LOVRO.md) | 20 | 15 | 14 | 6 | 5 | 1 / 6 / 8 / 0 |
| [Unassigned](team/UNASSIGNED.md) | 2 | 0 | 0 | 0 | 2 | 0 / 0 / 0 / 0 |

## How the initial split works

The initial split gave each person 13 paused tasks without a recorded blocker. Check access, availability and evaluation limits before starting any experiment.

- **Fabijan** · Reconstruction, registration and image analysis. Start with [1.20](tasks/1.20-fabijan/), [1.8](tasks/1.8-fabijan/) and [1.2](tasks/1.2-fabijan/).
- **Frane** · Existing factory, GUI, stopping policy and heat work, plus force curves. Start with [3.13](tasks/3.13-frane/), [3.19](tasks/3.19-frane/) and [1.14](tasks/1.14-frane/).
- **Lovro** · Simulator policies, TEM physics and geometry. Start with [3.24](tasks/3.24-lovro/), [3.21](tasks/3.21-lovro/) and [3.8](tasks/3.8-lovro/).

For [3.13](tasks/3.13-frane/), Frane leads the comparison and both contributors’ solutions are retained. Deferred tasks stay with their listed owner for tracking. Slack access for 3.2 and 3.3 stays parked. [1.26](tasks/1.26-held/) and [2.11](tasks/2.11-held/) remain on safety hold.

## Update progress

Run one command from the repo root with your task ID. These examples show the three options for 1.20.

```sh
python3 tools/board.py --set 1.20 working
python3 tools/board.py --set 1.20 done
python3 tools/board.py --set 1.20 reset
```

Use **working** when you start and **done** when your work is complete and the handoff is current. Use **reset** to clear your mark. Without a mark, blocked, deferred, parked and reserved tasks show as waiting. An independent positive or negative result counts as reviewed. Remaining tasks are open. The two safety holds stay outside the bars.

Commit the task record and regenerated files together, including `team/progress.svg`. The shared dashboard reflects changes merged into main. Status edits never start jobs, change evidence or submit results.

## Editing and checks

Edit `tasks/<id>-<owner>/task.json` in your branch. Set `owner` to `Fabijan`, `Frane` or `Lovro`. Leave both safety holds at `null`. After changing an owner run `python3 tools/owners.py` in a clean checkout with only that record edited. It uses Git to rename the folder and updates links. Stage the remaining edits with the rename. Update the result, comparison conditions, next steps and tracked sources together. Use a single stop reason or three prioritized actions.

```sh
python3 tools/board.py
python3 tools/board.py --check
python3 -m unittest discover -s tools
```

Use Python 3.10 or later from the repository root. Commit the edited records with the regenerated pages. When parallel edits overlap, merge the records first and regenerate the shared tables once. If the source snapshot changes, check the review map in `tools/sources.json` against the new reports first.

Keep large inputs, private access links and credentials out of Git. The team split does not authorize science runs, hardware, submissions or paid services.

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
