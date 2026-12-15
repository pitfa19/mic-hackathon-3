# MLM3 agent tasks (3.13, 3.12, 3.11), measured 14 Dec 2026

The agent that ran these was cut off by a server restart. Numbers below are copied from the logs it left in `logs/`.

Setup: `MLM3_Challenges` and `EDMORE` (the twins) cloned here, one venv in `.venv`. Run from `MLM3_Challenges/`.

| Task | What ran | Score printed | Wall time | Log |
|---|---|---|---|---|
| 3.13 Skill Factory | organisers' example skills folder through `python -m mlm3.skills` | 0.193 (tem_autofocus ok on seeds 1 to 3, the other 4 skills "no skill") | 36 s | logs/skills_example.log |
| 3.12 GUI agent | do-nothing agent `baselines/gui_noop_agent.py` through `python -m mlm3.gui_agent`, level 1 | 0.095 (parse 0.175; tem300 0.118, tem200 0.130, sem 0.036) | 155 s, 782 MB RAM | logs/gui_noop_L1.log |
| 3.11 Zone axis | organisers' example through `python -m mlm3.zone_axis` | 0.0000 over 8 specimens | 525 s | logs/zone_axis_example.log |

Not finished: a second GUI run that reads the page structure as a reference (`logs/gui_refdom_L1.log`) stopped after 2 tasks. Hours-to-demo were not estimated by the agent.
