> **Historical snapshot.** Use the [task board](../../README.md) for status and the [team split](../../TEAM.md) for ownership. Automation is paused.

# Who runs what (two machines, synced through GitHub)

The laptop has all data and per-task venvs. The mini has code, small files and re-downloads its own data.

| group | tasks | machine |
|---|---|---|
| S1 to S6 scouts | all | laptop (moved from mini) |
| P1 recon | 1.2, 1.25, 1.5, 1.20 | laptop |
| P2 skills | 3.13 | laptop (moved from mini) |
| P3 seg QA | 1.8 | laptop |
| P4 GUI agents | 3.12, 3.22, dossiers 3.2, 3.3, 3.1, 3.4 | laptop (moved from mini) |
| P5 cascade | 2.3 | laptop (moved from mini) |
| P6 forensics | 1.3 | laptop (moved from mini) |
| P7 trust | 3.19, 3.20, 1.18 | laptop |
| P8b gyms | 3.18, 3.25, 2.8 | laptop (Opus 5.5) |
| P8c tracks | 2.11, 1.26 | laptop (Codex gpt-6.3-astra, see bio note) |
| F1 lung membranes | 1.11 | Frane's laptop (claimed 2026-12-15 17:17, work in `bio-seg/bm111/`, pushed to branch `frane`) |
| F1 agents | 3.12, 3.13, 3.19 | Frane's Mac mini + Kaggle (claimed 2026-12-16 ~15:30, work in `agents-f1/`, pushed to branch `frane`). P4 and P2 results so far: 0.173 and 0.184 |
| P9 bio and data | 1.19, 1.21, 1.17, 1.22, 1.23, 1.24, 1.1, 1.4, dossier 1.16 | laptop |
| P10 MLM3 physics | 2.4, 2.5, 3.11, 3.23, 3.24 | laptop (moved from mini) |
| P11 TEM twins | 3.7, 3.8, 1.9, 1.10, 3.9, 3.6 | laptop (moved from mini) |
| P12 physics and active | 2.1, 2.2, 2.6, 2.7, 2.9, 2.10, 3.21, 3.14, 3.10, 3.5 | laptop (moved from mini) |
| P13 registration and AFM | 1.6, 1.7, 1.13, 1.14, 1.15, 1.12, dossiers 3.15, 3.16, 3.17 | laptop |
| V1, V2 verifiers | all | laptop, after all solvers finish |

Rules for two machines:
- `results.jsonl`, `methods.jsonl` and `NOTES.md` merge by union (see .gitattributes), so append-only lines from both machines merge cleanly.
- Only the mini coordinator edits `LEDGER.md`. Laptop solvers report in `<folder>/RESULTS.md` and `results.jsonl` (with `"machine":"laptop"`), and the coordinator folds those into the ledger.
- On each machine, a single committer pushes (mini: the coordinator, laptop: the parent session). Always `git pull --rebase` before pushing, and never force.
- Laptop solvers use their folder's own `.venv` (it already exists), not `.venv-shared`.

Bio safeguard note (2026-12-15): Opus 5.5's biology safeguards blocked an agent on 2.11 (phage) and 1.26 (SARS-CoV-2 tracks). The owner's rule: any task an Opus 5.5 agent gets blocked on moves to a Codex agent (gpt-6.3-astra, reasoning medium). Do not rephrase prompts to get past the safeguard. On the mini, the coordinator spawns a Codex T3 delegate (or logs the task as blocked if it can't) and records that in the ledger.

Move to laptop (2026-12-15, ~17:00): the mini link through the tailnet relay was too flaky, so the owner moved ALL work to the laptop. The mini coordinator stops its agents, then commits and pushes partial results (scout-S1.md, scout-S3.md and any others). Laptop agents read them after a `git pull --rebase`. Separate scout agents were dropped: each laptop solver does its own literature search with the MCP tools and reads any scout files that exist. On the laptop, the parent session is the only committer, and it also folds results into LEDGER.md.
