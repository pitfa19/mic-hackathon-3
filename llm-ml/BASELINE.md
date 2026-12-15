# LLM and ML tasks (1.3, 1.21, 2.3), measured 14 Dec 2026

The agent that ran these was cut off by a server restart. Numbers are from the logs it left, plus the 2.3 scorer rerun afterwards.

| Task | What ran | Metric printed | Wall time |
|---|---|---|---|
| 1.3 Decision forensics | `.venv/bin/python t13_baseline.py` (hand features + conditional logit, held-out folds; log `t13_baseline.log`) | real GPT traces 31.7% top-1 (n=300), simulated 61.0% (n=700), chance 5%. Training on one GPT trace and testing on another gives 1 to 11% | 295 s |
| 1.21 Steel segmentation | `t121_b0.py` (log `t121_b0.log`), 144 train, 20 val, 7 test, 512x512, Apple GPU | Otsu test mIoU 0.700. Small U-Net (483k params) val mIoU 0.812 at epoch 10, about 15 s per epoch. Run cut at epoch 11, no test number for the U-Net | about 3 min |
| 2.3 Cascade hunters | `t23_run_baseline.py` then `.venv/bin/python -m cascade_hunters.score t23_my_dev.csv` | weighted near-hit rate 0.917 on dev (easy 1.00, medium 0.90, hard 0.90, 20 each) | under 1 min after data download |

1.3 finding: the three GPT traces weight different features, so one reward function does not transfer between them.
2.3: the 240 test cases are scored by the organisers. Dev is scored locally.
