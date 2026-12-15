# Part A: agent and instrument-control analogues for the 3.x challenges (researched 15 Dec 2026)

Scope: public web and local files only. Every claim below links to its source. Leaderboard snapshots are the copies already saved in /workspace/hf44/src (osworld.xlsx, wa.xlsx, ssp.json, mleb.html), read on 15 Dec 2026.
"Team repo" marks what the team's own workspace (pitfa19/mic-hackathon-3, read-only copy at /workspace/hf44/teamrepo) already records.

## A1. GUI / computer-use agents (for 3.12, 3.22)

### OSWorld leaderboard (snapshot src/osworld.xlsx)
Best entry per agent, 100-step setting unless noted:

| Agent | Type | OSWorld success | Link |
|---|---|---|---|
| Intelligence-Indeed Agent | agentic framework, coding actions | 90.19% | https://github.com/intelligence-indeed/intelligence-indeed |
| claude-fable-5 | general model | 85.96% | https://www.anthropic.com/claude/fable |
| Pointer Agent w/ Opus 4.7 | agentic framework, coding actions | 83.64% | https://pointer.ai/blog/sota |
| OpenAPA w/ gemini-3.1-pro | agentic framework, coding actions | 78.34% | https://github.com/laiye-ai/open-apa |
| VLAA-GUI w/ Opus 4.5 | agentic framework, coding actions | 76.26% | https://ucsc-vlaa.github.io/VLAA-GUI/ |
| HIPPO Agent w/ Opus 4.5 | agentic framework, coding actions, single rollout | 74.48% | https://github.com/wadang/muscle-mem-agent |
| Agent S3 w/ Opus 4.5 + GPT-5, bBoN N=10 | agentic framework, multiple rollouts | 72.58% | https://arxiv.org/abs/2510.02250 |
| Agent S2.5 w/ o3 | agentic framework | 56% | https://github.com/simular-ai/Agent-S |
| UI-TARS-2-2509 | specialized model | 53.1% | https://arxiv.org/pdf/2509.02544 |
| Agent S2 w/ gemini-2.5-pro (50 steps) | agentic framework | 45.76% | https://arxiv.org/abs/2504.00906 |
| claude-3-7-sonnet (50 steps) | general model | 35.8% | https://www.anthropic.com/news/claude-3-7-sonnet |
| OpenAI computer-use-preview | specialized model | 31.4% | https://openai.com/index/computer-using-agent/ |
| UI-TARS-1.5-7B | specialized model | 29.6% | https://seed-tars.com/1.5 |

What the top approaches did, from their own papers and READMEs:
- **Agent S3 / Behavior Judge** (arXiv:2510.02250): runs the task several times and picks the best rollout. It summarizes each run as a "behavior narrative" and compares candidates at that level. It reports 72.6%, above the 72.36% human level. Single rollouts are brittle because small errors compound. https://arxiv.org/abs/2510.02250
- **Agent S2** (arXiv:2504.00906): splits the work between generalist and specialist models. It uses "Mixture-of-Grounding" for precise localization and "Proactive Hierarchical Planning" that revises plans as observations come in. It reports 18.9% and 32.7% relative gains over Claude Computer Use and UI-TARS at 15 and 50 steps. https://arxiv.org/abs/2504.00906
- **UI-TARS** (arXiv:2501.12326): an end-to-end model that takes screenshots only. It uses a unified action space, "System-2" reasoning (task decomposition, reflection, milestone recognition), and iterative training on filtered online traces with reflection. https://arxiv.org/abs/2501.12326
- **OpenAPA** (README): built on Agent-S principles. A main orchestrator reflects on the previous step and the screenshot, then decides. A separate grounding agent returns click coordinates, and a code agent handles data processing. It plans by goals, not action details, keeps acquired knowledge in a shared runtime context, and prunes the session with a sliding window. https://github.com/laiye-ai/open-apa
- **HIPPO Agent** (README, 74.5% on OSWorld-Verified): keeps task-level working memory (facts, state, completed subgoals, checkpoints) and retrieves it selectively. It adds guardrails: a finish check that verifies evidence before accepting "done", a plan-quality check that replans if a plan is too short, and a feasibility pre-check. It also curates the toolset, e.g. splitting "click UI element" from "click image region". https://github.com/wadang/muscle-mem-agent
- **Efficiency** (OSWorld-Human, arXiv:2506.16042): large-model calls for planning, reflection and judging cause most of the latency, and later steps can take 3x longer than early ones. Even the best agents take 2.7 to 4.3x more steps than humans. https://arxiv.org/abs/2506.16042

### WebArena leaderboard (snapshot src/wa.xlsx)
Top entries: Narada AI Code 86.1% (closed); Deepseek v3.2 / WebTactix 74.3%; OpAgent 71.6% (https://github.com/codefuse-ai/OpAgent, local copy src/opagent.md); ColorBrowserAgent 71.2%, whose note says "site-specific knowledge adaptation & progressive summarization for long-horizon tasks"; Claude Code + GBOX MCP 68.0%; IBM CUGA 61.7%. Earlier: Agent Workflow Memory 35.5%. Source: the WebArena leaderboard spreadsheet saved as src/wa.xlsx (repo https://github.com/web-arena-x/webarena).
Takeaway: coding agents (Claude Code + MCP) and agents that adapt to the specific site rank high. WebArena gives agents the page's accessibility tree, while 3.12 forbids the DOM at run time. So WebArena transfers less directly than OSWorld or ScreenSpot.

### ScreenSpot-Pro (grounding on professional, high-resolution software; leaderboard https://likaixin2000.github.io/ScreenSpot-Pro-GUI-Grounding/, snapshot src/ssp.json)
- Top: GroundCascade (Indeed-UI-32B + KV-Ground-8B) 85.1%, and GroundCascade (Indeed-UI-32B + Indeed-UI-8B) 85.0%. The description: a training-free geometric consistency cascade with a 32B primary/verifier, a conditional 8B helper, a fixed 0.5 zoom, self-consistency and cross-model agreement gates, and 2.572 model calls per example on average.
- Zoom-in helps small targets: Indeed-UI-8B goes from 73.4% to 81.0% with zoom-in, and Indeed-UI-32B from 73.3% to 82.7%.
- GPT-5-high (resized) scores 6.0%. General frontier VLMs are poor at precise grounding on dense professional UIs.
- Team repo: proposes GroundNext-7B (m-S3-09) as a zero-shot fallback.

### Instrument-specific GUI benchmarks (closest to 3.12 / 3.22)
- **LabOSBench** (2026), https://arxiv.org/abs/2606.16802. Browser-based scientific-instrument simulators: 96 subtasks over 8 instruments including SEM, SPM and TEM. Best subtask average: GTA1 w/ GPT-5.5 at 0.814, against 0.924 for humans. GTA1 leads on activation/alignment and measurement configuration. The authors say agents "struggle with feedback-driven operations and long-horizon workflow execution", and that agentic frameworks help "only when their recovery strategies align with scientific-instrument operation semantics". They also log widget, text and state grounding accuracy as diagnostics.
- **Owl-AuraID 1.0** (2026), https://arxiv.org/abs/2603.29828. A GUI-native agent that operates proprietary instrument software through the same screens as humans. It uses reusable, parameterized GUI-operation skills learned from expert demonstrations, plus data-analysis script skills. It lists self-supervised skill induction (exploration or reading manuals) as future work.
- **AILA / AFMBench** (2025), https://doi.org/10.1038/s41467-025-64105-7. Multi-agent LLM control of a real AFM, evaluated on 100 physically executed tasks. Critical calibration operations are restricted to humans.

## A2. Code-writing agents with verification loops and skill libraries (for 3.13)

- **Voyager** (2023), https://arxiv.org/abs/2305.16291. Three parts: an automatic curriculum, an ever-growing skill library of executable code, and iterative prompting that feeds back environment feedback, execution errors and self-verification. A program is committed to the library only after a self-verification module confirms task completion. Skills are reusable across worlds.
- **AIDE** (2025), https://arxiv.org/abs/2502.13138. Treats ML engineering as tree search over code. A policy chooses to draft a new solution, debug a buggy node (within a limited debug depth), or improve the best solution, guided by validation scores.
- **MLE-bench** leaderboard (snapshot src/mleb.html; repo https://github.com/openai/mle-bench): AIDE (o1-preview) 17.1%; later search/evolution agents score much higher, e.g. MLEvolve (Gemini-3-Pro) 61.3%, Famou-Agent 2.0 64.4%. The gain comes from better search and selection over code, but these results are on Kaggle-style ML tasks, not instrument skills.
- **CoEvoSkills** (2026, team repo m-S3-02), https://arxiv.org/abs/2604.01687. A skill generator plus a surrogate verifier; the team repo also cites held-out oracle checks.
- **Skill-V** (team repo m-S3-03), arXiv:2610.11781; **SkillFoundry** (team repo m-S3-04), arXiv:2604.03964. These are team-recorded; I did not re-open them.
- **Previous hackathon (2025) overall winner H-051**, "Interpretable Digital Twins for Autonomous STEM Aberration Correction": https://kaliningroup.github.io/mic_hackathon_2/awards/, code https://github.com/tyh0123/RL_STEM. The repo as it stands today (commits from 2025-12-16 to 2026-11-29) has an agent loop of "C1A1 gate → measure → decide → apply". After a session, run_analysis.py "reads logs/, updates skills/decision_rules.md". A rule_compiler then compiles those rules into a standalone program that "makes the same decisions with no LLM calls", and stops and hands back on states the rules do not cover. That is close to the 3.13 pattern of an LLM discovering rules that later run without an LLM. Caveat: the repo kept evolving after the hackathon, so the current code may differ from the winning submission.

## A3. RL for atom manipulation and e-beam fabrication (for 3.18)

- **Chen et al. 2022**, "Precise atom manipulation through deep reinforcement learning", Nat Commun, https://arxiv.org/abs/2203.06975 and https://doi.org/10.1038/s41467-022-35149-w. STM manipulation of Ag adatoms on Ag(111).
  - Reward: +1 on success (final error below a/sqrt(3)) and -1 otherwise, plus potential-based shaping -(eps_{t+1} - eps_t)/a.
  - Actions: a continuous 6-D vector (bias V in 5 to 15 mV, conductance, and tip start/end positions).
  - Algorithm: SAC with replay. The agent was trained only on real-world data and reached optimal precision after about 2000 training episodes.
  - It is combined with path planning to assemble a 42-atom lattice, and it is more robust to tip apex changes than fixed parameters.
- **Vasudevan, Ghosh, Ziatdinov, Kalinin 2021**, "Exploring electron beam induced atomic assembly via reinforcement learning in a molecular dynamics environment", Nanotechnology, https://arxiv.org/abs/2104.11635 and https://doi.org/10.1088/1361-6528/ac394a.
  - An MD environment where beam kicks change atom velocities.
  - Reward R = w0*d_S + w1*d_c + w2*A_sum: dopant-dopant distances, distance to the lattice centre, and the magnitude of the imparted actions. The action-magnitude penalty acts as regularization.
  - The high stochasticity led to conservative policies.
- **Schwarzer et al. 2025**, "Learning and Controlling Silicon Dopant Transitions in Graphene Using Scanning Transmission Electron Microscopy", Adv Mater Interfaces (team repo m-P8b-01), https://doi.org/10.1002/admi.202400998 and https://arxiv.org/abs/2311.17894. Learns transition probabilities from STEM data, then uses them to guide one Si atom to target sites.
- **Wu et al.**, "Autonomous fabrication of tailored defect structures in 2D materials using machine learning-enabled STEM" (team repo m-P8b-03), https://arxiv.org/abs/2507.01194.
- **Narasimha et al.**, RL for STM assembly of CO on Cu(111) (team repo m-P8b-02), https://arxiv.org/abs/2508.02581.
- **AtomFab Gym** (challenge repo): https://github.com/glorenz1/atomfab-gym. Actions are Discrete(9K): choose a Si slot, one of its three neighbours, and 1 to 3 exposure units. Observations include transition probabilities and an action mask. The baselines are random, greedy and dose_aware. Source: local copy src/atomfab.md.

## A4. Autonomous microscopy, sequential acquisition and stopping (for 3.2, 3.3, 3.19)

- **Ziatdinov et al. 2022**, "Bayesian Active Learning for Scanning Probe Microscopy: From Gaussian Processes to Hypothesis Learning", ACS Nano, https://arxiv.org/abs/2205.15458 and https://doi.org/10.1021/acsnano.2c05303.
- **SEEK**, expert-knowledge active learning with deep kernel learning in SPM (2024), https://arxiv.org/abs/2408.02071.
- **Ueda et al. 2021**, "Automated stopping criterion for spectral measurements with active learning", npj Comput Mater, https://doi.org/10.1038/s41524-021-00606-5. Stops when the posterior generalization-error improvement falls below a preset ratio.
- **STEMGym** (2026, team repo m-S3-17), https://arxiv.org/abs/2606.29592. Across 33 agent configurations, the analyst (perception) pipeline dominated dose efficiency. A trained CNN analyst with naive raster scanning raised DEC-AUC 5.5x (0.287 vs 0.052). Bayesian or adaptive navigation gave no statistically significant further gain. VLMs were about 13x worse than task CNNs on defect analysis.
- **Previous ML-for-Microscopy hackathons:**
  - 2025 awards: https://kaliningroup.github.io/mic_hackathon_2/awards/. Submissions: https://kaliningroup.github.io/mic_hackathon_2/submissions/.
    - Overall winner H-051, described under A2.
    - 2nd overall H-065, "Autonomous Identification of Metal Microstructural Features via Latent Space Mapping-Based Microscope Control". It encodes EBSD patterns into a latent space and adaptively guides acquisition to cut the number of measurements. Code is on Box only.
    - Best Interactivity H-022, "DeepScan Pro", https://github.com/msehabibur/mic-hackathon-25. It uses a RegNet backbone with PCA, an Isolation Forest "surprisal map", few-shot logistic regression from user clicks, CLIP text search, and a TSP stage path exported as JSON. It reports 80% defect capture while scanning 15% of the area (simulated on SrTiO3).
  - 2024 winners: https://kaliningroup.github.io/mic-hackathon/. 2nd place AutoScriptCopilot, https://github.com/xyin-anl/AutoScriptCopilot: a state-machine TEM workflow on AutoScript with foundation-AI parameter recommendation and image-quality checks.
  - I found no per-challenge winner writeups for active-experiment tasks beyond these project descriptions.

## A5. Per-challenge: best analogue and transferable points

### 3.13 AI Skill Factory (priority; team ledger rank 2, baseline 0.193 = 1/5 skills)
- **Best analogue:** Voyager's skill library with self-verification (https://arxiv.org/abs/2305.16291), plus AIDE-style draft/debug/improve search over code (https://arxiv.org/abs/2502.13138). The closest microscopy precedent is the 2025 winner H-051's rule_compiler, which turns learned decision rules into an LLM-free program (https://github.com/tyh0123/RL_STEM).
- Transferable points:
  1. Commit a skill to the library only after an automatic verifier confirms success (Voyager). In 3.13 the verifier is skills.check on development seeds.
  2. Feed execution errors and environment feedback back into the next code revision, and cap debug attempts (Voyager; AIDE's debug depth).
  3. Keep shared helpers (normalise, image-to-stage calibration, blob detector) as separate reusable skills that other skills call (Voyager's compositional library).
  4. Spend LLM calls on generation and repair only. The scored skills make zero LLM calls, which matches OSWorld-Human's finding that model calls dominate latency.
- Team repo already has: scout-S3 plan for a generate-run-diagnose-repair loop with CoEvoSkills, a Skill-V acceptance gate on development seeds, EDMORE reference routines (m-S3-01), a hidden stage-scale-error risk, and a note that scores divide by (1 + runtime/300).

### 3.12 Universal Agent for GUI Instrument Control (priority; team ledger rank 4, baseline 0.095)
- **Best analogue:** LabOSBench (https://arxiv.org/abs/2606.16802), a benchmark of GUI agents on simulated SEM/SPM/TEM interfaces. For grounding, use ScreenSpot-Pro (https://likaixin2000.github.io/ScreenSpot-Pro-GUI-Grounding/). OSWorld is the general analogue (https://os-world.github.io).
- Transferable points:
  1. Grounding is the bottleneck on dense professional UIs. Use a specialist detector plus zoom-in refinement; on ScreenSpot-Pro, zoom-in lifted Indeed-UI-8B from 73.4% to 81.0%, while GPT-5-high scored 6.0%. Training a detector on the bench's labelled screenshots fits this.
  2. Closed-loop adjustment and recovery are where agents fail (LabOSBench). After each action, verify the effect from a fresh screenshot, e.g. read-out OCR or indicator change, and retry with smaller steps.
  3. Keep task state in explicit memory and verify "done" with evidence before stopping (HIPPO, https://github.com/wadang/muscle-mem-agent).
  4. Prefer deterministic macros over per-step VLM calls, because model calls dominate latency and step count (OSWorld-Human, https://arxiv.org/abs/2506.16042).
- Team repo already has: a plan to train YOLO11n on about 3,000 bench screenshots using gui_elements DOM truth (DeskForge recipe m-S3-08), deterministic macros with OCR checks, and a GroundNext-7B fallback.

### 3.22 Autonomous TEM Operation Through a Browser Interface (team ledger rank 13, "High win chance")
- **Best analogue:** LabOSBench, the same family of web-based instrument simulators (https://arxiv.org/abs/2606.16802). Owl-AuraID is the GUI-skill system built for instrument software (https://arxiv.org/abs/2603.29828).
- Transferable points:
  1. Structured, key-bound controls do not need visual grounding. Use keyboard actions plus OCR of the on-screen panels.
  2. Check the goal with the simulator's own state report and with image metrics, not with the agent's self-assessment (HIPPO-style finish verification).
  3. Demonstrate recovery when the first adjustment fails (the brief asks for this). LabOSBench finds recovery strategy is what separates good agentic frameworks.
- Team repo already has: scout-S3 plan for keyboard + OCR closed loop, Thon-ring defocus fit from EDMORE autofunctions, and Claude as planner only.

### 3.2 Universal SEM Defect Hunt Agent (walled: invite needed; team ledger rank 9)
- **Best analogue:** no public leaderboard with winner writeups was found for a hosted SEM-twin defect hunt. The closest documented analogues are STEMGym (https://arxiv.org/abs/2606.29592) and DeepScan Pro (2025 H-022, https://github.com/msehabibur/mic-hackathon-25).
- Transferable points:
  1. Invest in the analyst, not the navigator. STEMGym found raster plus a good detector beats adaptive navigation.
  2. Keep VLMs out of the per-frame loop; they were about 13x worse than task CNNs on defect analysis (STEMGym).
  3. Low-mag overview first, detect candidates, then move the stage to them for high-mag confirmation (DeepScan Pro's preview-then-target design).
  4. Budget the actions: the score decays with time and dose (dossier 3.2).
- Team repo already has: dossier 3.2 with a deterministic alignment macro, mosaics per specimen, template-difference defect detection, and budget control.

### 3.3 Universal SEM Metrology Agent (walled: invite by email; team ledger rank 19)
- **Best analogue:** same twin as 3.2, so the same analogues apply. For measurement, see the papers in Part B (edge and profile based metrology).
- Transferable points:
  1. Share the alignment macro with 3.2.
  2. Analyst quality dominates (STEMGym).
  3. Stop refining once the tolerance is met.
- Team repo already has: dossier 3.3 with FFT-peak pitch, erf edge fits, and per-session pixel-size calibration against a stage move. It recommends taking 3.3 only as an add-on to 3.2.

### 3.19 Know When to Stop (priority; team ledger rank 6)
- **Best analogue:** selective prediction and conformal risk control. There is no Kaggle competition for accept/acquire-more/flag decisions. Papers: Geifman & El-Yaniv 2017 (https://arxiv.org/abs/1705.08500) and the stopping criterion of Ueda et al. 2021 (https://doi.org/10.1038/s41524-021-00606-5).
- Transferable points:
  1. Set the accept threshold on held-out calibration data to meet a target risk, and report the risk-coverage curve (selective classification).
  2. Decide "acquire more" by comparing the expected gain from the next observation with its cost (stopping-criterion literature).
  3. Fix the measurement first: the team found the baselines lose to a constant guess because the threshold is fitted for IoU, not area fraction.
- Team repo already has: scout-S6 diagnosis (best-of-four-views 9.8 pp vs 14.26 pp constant; only 6/12 ROIs have any view within tolerance), and a plan with Exemplar/DINOv3 segmentation, conformal selective risk control, and low-count denoising.

### 3.18 Reinforcement learning for atomic fabrication (team ledger rank 44)
- **Best analogue:** Vasudevan et al. 2021 on RL for Si-dopant assembly in graphene in an MD environment (https://arxiv.org/abs/2104.11635), and Chen et al. 2022 (https://arxiv.org/abs/2203.06975).
- Transferable points:
  1. Shape the reward with target-distance terms plus a penalty on action magnitude or exposure (Vasudevan; AtomFab reward_weights).
  2. Potential-based shaping on distance-to-target speeds learning (Chen).
  3. Expect stochastic transitions. Vasudevan found conservative policies, and the team's greedy baseline (87.5%) beats its Q-learners (56.2% / 18.8%). Start from greedy or dose-aware planning and add learning for exposure.
  4. Use the legal-action mask and evaluate against the paired baselines.
- Team repo already has: results.jsonl baselines (greedy 0.875, dose_aware 0.8125, shaped Q 0.5625, sparse Q 0.1875, random 0.125) and papers m-P8b-01..03.

## Gaps
- I found no public competition with published winner writeups for GUI control of scientific instruments. LabOSBench reports benchmark scores, not a contest.
- I found no winner writeups for the 3.2/3.3 hosted Virtual SEM leaderboards.
- The H-051 repo has evolved since the 2025 hackathon, so its current design may not be exactly what won.
