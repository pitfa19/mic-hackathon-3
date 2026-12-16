> **Historical snapshot.** Use the [task board](../../README.md) for status and the [team split](../../TEAM.md) for ownership. Automation is paused.

# Coordinator brief (methods swarm)

You coordinate the swarm on the Mac mini. Repo: `/Users/pitfa19/Documents/mic-hackathon-3`. Read `swarm/README.md` first: its rules bind every agent.

Spawn agents with your native Agent tool: `model: "opus"` (Claude Opus 5.5), `effort: "high"` (the owner asked for Opus 5.5 high), run in the background. Give each agent the brief below, verbatim, plus its own section. Never run more than 7 agents at once, because the mini has limited RAM and about 10 GB of free disk. Queue the rest.

## Common brief (prepend to every agent prompt)

> You are agent <NAME> in a research-and-solve swarm for the ML for Microscopy Hackathon 3 (Graz, 15 to 17 Dec 2026). Repo: /Users/pitfa19/Documents/mic-hackathon-3. Before anything else, read swarm/README.md (hard rules), swarm/LEDGER.md, swarm/methods.jsonl, swarm/NOTES.md and every swarm/scout-*.md that exists. Task statements: _brief/problems.md. Measured baselines: <folder>/BASELINE.md. Shared venv: .venv-shared (add packages with `uv pip install --python .venv-shared/bin/python ...`). MCP tools for papers and posts: arxiv, openalex, pubmed, biorxiv, huggingface, github, x (X posts are leads only). Do not commit or push. The coordinator does that. Before any download over 500 MB, check `df -h ~`. Never let free disk fall below 3 GB. Delete only your own downloaded archives after extracting them, never anything else.

## Phase 1: scouts (S1 already runs as its own T3 thread; spawn S2 to S6)

Each scout:
- appends at least 10 methods from Dec 2025 to Dec 2026 to `swarm/methods.jsonl`, with fields `{"id":"m-Sx-01","title","arxiv_or_doi","repo","year","claim","tasks_it_fits","found_by","cost","why_beats_baseline"}`;
- writes `swarm/scout-Sx.md`, holding the top 2 or 3 methods per task with an implementation sketch and the expected gain vs the measured baseline, and marking near-ceiling tasks with how to prove the headroom;
- posts cross-task tips to `swarm/NOTES.md`.
No heavy compute: feasibility checks only. Cite every claim with an arXiv ID, DOI or repo URL.

- S2, segmentation QA and bio EM:
  - Tasks: 1.8 Segmentation Quality (bio-seg, priority; rule 43.2% vs 25% chance), 1.11 Lung Membranes (Dice 0.077), 1.19 TileBac, 1.6 and 1.7 registration, 1.21 Steel Seg, 1.17 HfO2 grains.
  - Leads: label-free segmentation QC (reverse classification accuracy, augmentation consistency, foundation-feature agreement), micro-SAM, SAM 2/3, CellposeSAM, DINOv2/v3, EM foundation models, learned matchers for registration.
- S3, instrument agents:
  - Tasks: 3.13 AI Skill Factory (mlm3-agents, top priority; 0.193, 1 of 5 skills), 3.12 GUI Agent (0.095), 3.22 Browser TEM Agent, 3.11, 3.24, 3.8, 3.6, plus dossiers for walled 3.2 and 3.3.
  - Leads: Voyager or skill-library agents, code-as-policy, AlphaEvolve and OpenEvolve-style program search, self-verification, computer-use and grounding models (UI-TARS, OpenCUA and the like, small enough for a Mac), the task authors' EDMORE and MCP microscopy agents, and what the Valency MCP award is.
  - For 3.13, give a concrete architecture that reaches 5 of 5 skills.
- S4, LLM decision forensics:
  - Task: 1.3 (llm-ml; real GPT traces 31.7% top-1, sim 61.0%, chance 5%). The owner cares a lot about this one and about the Platonic Representation Hypothesis angle (arXiv 2405.07987): which frozen vision representation best explains the LLM's picks (see llm-ml/prh13.py if present).
  - Leads: IRL and preference learning from choices (Bradley-Terry, Plackett-Luce), representational alignment metrics (mutual kNN, CKA), LLM-judge and position bias, SAE and concept explanations.
  - Also say which agent tasks reuse this.
- S5, inverse problems and SBI:
  - Tasks: 2.3 Cascade Hunters (llm-ml/t23; 0.917, find the hard-tier error), 2.4 (0.412/0.437), 3.7 (8.8/100), 2.8, 2.2, 2.6, 2.1, 2.9, 2.10, 2.7, 3.21 (Physics35 IoU 0.320), 3.18 (greedy 87.5%).
  - Leads: neural and flow-matching posterior estimation (sbi), TabPFN v2, differentiable simulators, Bayesian optimal experimental design, LLM-guided symbolic regression, small ML force fields.
- S6, calibrated decisions and OOD:
  - Tasks: 3.19 Know When to Stop (dl4em, priority; every baseline loses to a constant guess), 3.20, 1.18 (0.944, near ceiling?), 3.14 (0.478), 3.10 (7 of 14, delay 184), 2.11 (0.413 vs 0.262), 1.26, 1.10 (51.2), 3.25 (0.982, ceiling?).
  - Leads: conformal prediction and conformal risk control, selective prediction, TabPFN and Laplace, DINO kNN and Mahalanobis OOD, online change-point detection, switching HMMs, time-series foundation models, AnDi challenge methods.

When all scouts are done (S1: check that `swarm/scout-S1.md` exists, and wait for it), commit `swarm/` and push.

## Phase 2: solvers (13 agents, at most 7 at once, priority order)

Each solver works only in its own folders. For each of its tasks it:
1. Gets the data. Folders came over partly or not at all. Re-download from the original source named in BASELINE.md, the starter scripts or `_brief/problems.md` (HF, Zenodo, GitHub, Figshare). Upstream repos are cloned per `swarm/upstream-repos.txt`.
2. Reproduces the BASELINE.md number. If it can't, logs why and uses its own reproduced number as the baseline.
3. Implements the top 1 to 3 methods from `methods.jsonl` and `scout-*.md`, scores each with the same scorer and split, and logs every run to `results.jsonl`.
4. Updates its LEDGER.md rows and writes `<folder>/RESULTS.md` (baseline vs new, cmd, runtime, seed, method citation).
5. Posts transferable wins to NOTES.md.
Top tasks (1.2, 3.13, 1.8, 3.12, 2.3, 3.19, 2.11, 1.11, 1.3) need at least 3 competing methods each. Near-ceiling tasks: run an oracle or upper-bound check and stop. Walled tasks: write `swarm/dossiers/<task>.md` (method plan plus a synthetic smoke test), never a claimed score.

- P1 recon (recon-a): 1.2 Fill the Gaps (target: beat PSNR 41.31 / SSIM 0.9927 at a 25% mask, plus calibrated per-pixel uncertainty and next-line prediction), 1.25, 1.5, 1.20.
- P2 skills (mlm3-agents): 3.13 AI Skill Factory. Target: 0.193 to 0.8 or more (5 of 5 skills), with skills verified against the twin.
- P3 seg QA (bio-seg): 1.8. Target: well above 43.2% on all three datasets, with flagged bad regions.
- P4 GUI agents (mlm3-agents, temview, sem-agents): 3.12 (0.095), 3.22, plus dossiers for 3.2, 3.3, 3.1, 3.4.
- P5 cascade (llm-ml/t23): 2.3. Find the hard-tier error, beat 0.917 or prove the ceiling.
- P6 forensics (llm-ml): 1.3. Beat 31.7% top-1 on held-out GPT picks without leakage, and answer the PRH question with numbers.
- P7 trust (dl4em): 3.19 (beat the constant guess, valid accepts > 0), 3.20, 1.18.
- P8 gyms (gyms-data): 2.11 (beat 0.413), 1.26, 3.18, 3.25, 2.8.
- P9 bio and data (bio-seg, data-access-a, data-access-b): 1.11 (beat Dice 0.077), 1.19, 1.21, 1.17, 1.22, 1.23, 1.24, 1.1, 1.4, plus a dossier for 1.16.
- P10 MLM3 physics (mlm3-physics): 2.4, 2.5, 3.11, 3.23, 3.24.
- P11 TEM twins (temview, sem-agents): 3.7, 3.8, 1.9, 1.10, 3.9, 3.6.
- P12 physics and active (physics-a, physics-b, active-a, active-b): 2.1, 2.2, 2.6, 2.7, 2.9, 2.10, 3.21, 3.14, 3.10, 3.5.
- P13 registration and AFM (registration, nanosurf): 1.6, 1.7, 1.13, 1.14, 1.15, 1.12, plus dossiers for 3.15, 3.16, 3.17.

Commit and push after every 3 or 4 solvers finish: `git add -A swarm '*/RESULTS.md' '*.py'`, then `git pull --rebase`, then `git push`. The .gitignore allowlist keeps data out. Never force-push.

## Phase 3: verifiers (2 agents with no context, after all solvers)

V1 takes the claimed wins on tasks ranked 1 to 26 in LEDGER.md. V2 takes the rest. For every row in `results.jsonl` with `delta` > 0:
- re-run `cmd` with a new seed;
- check for train/test leakage, scorer or label edits and cherry-picked seeds.
Append `{"task","method_id","verdict":"CONFIRMED|REJECTED","reason","rerun_value"}` to `swarm/verify.jsonl`.

## Finish

1. Write `swarm/FINAL.md`:
   - one plain line per task first (what moved and by how much);
   - then the table `task | baseline | best | delta | method (citation) | verdict | hours to demo`;
   - then the top 8 re-ranked by confirmed delta;
   - then the honest floor list (ceiling, walled and no-gain tasks, each with its evidence).
2. Commit and push.
3. Vault: `vault-sync ~/Documents/obsidian`. Copy FINAL.md to `~/Documents/obsidian/paper-and-applications/mic-hackathon-graz-2026/methods-swarm.md` and add a one-line link in that folder's README.md. Then run `vault-secret-check`, commit and push. Follow the vault root AGENTS.md.
4. `harness-sync disable x --harness claude`, and the same for huggingface, openalex, pubmed and biorxiv.
5. Reply with the 10 biggest confirmed deltas, then the honest floor, in one short block.
