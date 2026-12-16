> **Historical snapshot.** Use the [task board](../../README.md) for status and the [team split](../../TEAM.md) for ownership. Automation is paused.

# Methods swarm (Graz MIC Hackathon 3)

**16 December** · [Frane’s handoff and deferred tasks by blocker](DEFERRED.md) · [Karla research board](karla-reports/README.md)

Goal: for every runnable task, try at least one AI method from Dec 2025 to Dec 2026 and score it against the measured baseline. Run on the Mac mini.

## Shared files (everyone reads all of them before starting)

- `LEDGER.md` has one row per task (all 62). An owner edits only the rows of their own tasks.
- `methods.jsonl` has one line per method found:
  `{"id","title","arxiv_or_doi","repo","year","claim","tasks_it_fits","found_by"}`.
  Before adding a method, grep for its arXiv ID or DOI, so nothing is added twice.
- `results.jsonl` has one line per run, wins and losses:
  `{"task","method_id","metric","baseline","new","delta","cmd","seed","runtime_s","agent"}`.
- `NOTES.md` is a free-form board. Post cross-task tips here (for example "method m012 also works for 1.25"), each with a date and your agent name.
- `dossiers/<task>.md` holds the method dossier for each walled task.

Appending: one write per line, using `>>` or Python `open(..., "a")`. Never rewrite `methods.jsonl` or `results.jsonl`.

## Git

Every agent works in the same checkout (`/Users/pitfa19/Documents/mic-hackathon-3`), so the shared files are visible right away, with no pull needed. Agents do NOT commit. The coordinator commits and pushes at the end of each phase.

## Rules (hard)

- Use the same scorer, split and data as the folder's `BASELINE.md`. Never edit scorers, held-out data or labels, and never tune on test data.
- Every result has a `cmd` that reproduces it from the repo root.
- Every method needs a real arXiv ID, DOI or repo URL. An X or HN post is a lead only, until a paper or repo confirms it.
- Negative results go into `results.jsonl` too.
- Walled tasks (3.1, 3.2, 3.3, 3.4, 1.12, 1.16, 3.15, 3.16, 3.17) get a dossier and a synthetic smoke test only, never a claimed score.
- Where the baseline is near its ceiling, run an oracle or upper-bound check, write down the headroom and stop.

## Envs

Use one shared venv: `/Users/pitfa19/Documents/mic-hackathon-3/.venv-shared` (uv, Python 3.12). Add packages with `uv pip install --python .venv-shared/bin/python <pkg>`. The disk is tight (about 10 GB free), so never download a model or dataset over 2 GB without posting in NOTES.md first. Data and upstream repos came over by rsync. `upstream-repos.txt` lists each repo's origin and commit.
