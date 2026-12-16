# Team split

[All tasks](README.md) · [Code and archives](SOURCES.md)

Fabijan, Frane and Lovro will choose the split together. A contribution is evidence of prior work. Only the owner field records responsibility. Frane retains 1.11.

| Worklist | Total | Paused | Reserved, deferred or held | Effort on paused tasks (low / medium / high / unknown) |
|---|---:|---:|---:|---|
| [Fabijan](team/FABIJAN.md) | 0 | 0 | 0 | 0 / 0 / 0 / 0 |
| [Frane](team/FRANE.md) | 1 | 0 | 1 | 0 / 0 / 0 / 0 |
| [Lovro](team/LOVRO.md) | 0 | 0 | 0 | 0 / 0 / 0 / 0 |
| [Unassigned](team/UNASSIGNED.md) | 61 | 47 | 14 | 1 / 22 / 23 / 1 |

## Make the split

1. Start with the [open worklist](team/UNASSIGNED.md). Pick a few P0 tasks each by familiarity with the code and data.
2. Balance the remaining tasks by effort and shared setup. Check access before counting blocked work toward a delivery target.
3. Agree on one owner per ID. Leave holds and reservations in place. Changing the owner never reactivates compute or expands access.
4. For each handoff, read the local result and its failure case together. Agree on the first test, metric and condition for stopping.

## Editing and checks

Edit `tasks/<id>/task.json` in your branch. Set `owner` to `Fabijan`, `Frane`, `Lovro` or `null`. Update the result, comparison conditions, next steps and tracked sources together. Use a single stop reason or three prioritized actions.

```sh
python3 tools/board.py
python3 tools/board.py --check
python3 -m unittest discover -s tools -p 'test_board.py'
```

Use Python 3.10 or later from the repository root. Commit the edited records with the regenerated pages. When parallel edits overlap, merge the records first and regenerate the shared tables once. If the source snapshot changes, check the review map in `tools/sources.json` against the new reports first.

Keep large inputs, private access links and credentials out of Git. The team split does not authorize science runs, hardware, submissions or paid services.

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
