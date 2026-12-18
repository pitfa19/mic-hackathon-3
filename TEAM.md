# Team split

[All tasks](README.md) · [Code and archives](SOURCES.md)

The initial split assigned 20 tasks per person. Frane retains his reservation on 1.11.

| Worklist | Total | In scope | In scope without a recorded blocker | P0 | Deferred, reserved or held | Effort in scope (low / medium / high / unknown) |
|---|---:|---:|---:|---:|---:|---|
| [Fabijan](team/FABIJAN.md) | 22 | 22 | 22 | 5 | 0 | 2 / 8 / 10 / 2 |
| [Frane](team/FRANE.md) | 20 | 20 | 19 | 5 | 0 | 0 / 9 / 11 / 0 |
| [Lovro](team/LOVRO.md) | 20 | 15 | 15 | 6 | 5 | 1 / 6 / 8 / 0 |
| [Unassigned](team/UNASSIGNED.md) | 0 | 0 | 0 | 0 | 0 | 0 / 0 / 0 / 0 |

## How the initial split works

The initial split gave each person 13 paused tasks without a recorded blocker. Check access, availability and evaluation limits before starting any experiment.

- **Fabijan** · Reconstruction, registration and image analysis. Start with [1.20](tasks/1.20/), [1.8](tasks/1.8/) and [1.2](tasks/1.2/).
- **Frane** · Existing factory, GUI, stopping policy and heat work, plus force curves. Start with [3.13](tasks/3.13/), [3.19](tasks/3.19/) and [1.14](tasks/1.14/).
- **Lovro** · Simulator policies, TEM physics and geometry. Start with [3.24](tasks/3.24/), [3.21](tasks/3.21/) and [3.8](tasks/3.8/).

For [3.13](tasks/3.13/), Frane leads the comparison and both contributors’ solutions are retained. Deferred tasks stay with their listed owner for tracking. Slack access for 3.2 and 3.3 stays parked. Fabijan owns the archived score checks for [1.26](tasks/1.26/) and [2.11](tasks/2.11/).

## Update progress

Run one command from the repo root with your task ID. These examples show the three options for 1.20.

```sh
python3 tools/board.py --set 1.20 working
python3 tools/board.py --set 1.20 done
python3 tools/board.py --set 1.20 reset
```

The board shows **Done** when `submission/submission.json` records the matching problem number, `status` of `submitted` and a confirmation time in `submitted_at`. Keep receipt IDs private. This takes precedence over earlier work marks and preserves the evidence history.

Use **working** when you start. The **done** command marks local work complete and shows as **Reviewed** until the team logs a Tally receipt. Use **reset** to clear your mark. Without a mark, blocked, deferred, parked and reserved tasks show as waiting. An independent positive or negative result counts as reviewed. Remaining tasks are open.

Commit the task record and regenerated files together, including `team/progress.svg`. The shared dashboard reflects changes merged into main. Status edits never start jobs, change evidence or submit results.

## Editing and checks

Edit `tasks/<id>/task.json` in your branch. Set `owner` to `Fabijan`, `Frane` or `Lovro`. Changing an owner keeps the task path stable. Rebuild the board after editing the record. Update the result, comparison conditions, next steps and tracked sources together. Use a single stop reason or three prioritized actions.

```sh
python3 tools/board.py
python3 tools/board.py --check
python3 -m unittest discover -s tools
```

Use Python 3.10 or later from the repository root. Commit the edited records with the regenerated pages. When parallel edits overlap, merge the records first and regenerate the shared tables once. If the source snapshot changes, check the review map in `tools/sources.json` against the new reports first.

Keep large inputs, private access links and credentials out of Git. The team split does not authorize science runs, hardware, submissions or paid services.

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
