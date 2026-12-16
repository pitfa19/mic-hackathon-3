# Agents in this repo

- Task board, ownership and progress marks: [TEAM.md](TEAM.md). Records live in `tasks/<id>-<owner>/task.json`, pages are built by `tools/board.py`.
- Submitting a task (paper, video, public code, form): skill `mic3-submission` in `.agents/skills/`, which routes to `mic3-paper` and `mic3-video`. The shared look and templates are in `shared/submission-kit/`.
- The task owner writes all prose and records the narration. Agents build everything else and leave facts beside each prose slot.
