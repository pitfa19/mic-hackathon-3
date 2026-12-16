"""append one run to swarm/results.jsonl. usage: logres.py task method_id metric baseline new cmd seed runtime_s"""
import sys, json
from pathlib import Path
t, mid, metric, base, new, cmd, seed, rt = sys.argv[1:9]
base, new = float(base), float(new)
row = {"task": t, "method_id": mid, "metric": metric, "baseline": base, "new": new, "delta": round(new - base, 4),
       "cmd": cmd, "seed": int(seed) if seed.lstrip("-").isdigit() else seed, "runtime_s": float(rt), "agent": "P1", "machine": "laptop"}
with open(Path(__file__).resolve().parents[2] / "swarm" / "results.jsonl", "a") as f: f.write(json.dumps(row) + "\n")
print(json.dumps(row))
