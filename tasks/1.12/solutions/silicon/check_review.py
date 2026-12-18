"""Recount saved comparison steps and check the actual repeated locations."""
from pathlib import Path
from itertools import combinations
import json

root = Path(__file__).resolve().parent
load = lambda path: json.loads(path.read_text())
headers = load(root / "headers.json")
locations = {(h["series"], h["index"]): (h["item_name"], tuple(h["offset_um"])) for h in headers}
assert len(locations) == len(headers) == 40
series = {s for s, _ in locations}
pairs = set()
adjacent = {}
for name in series:
    scans = sorted(i for s, i in locations if s == name)
    for i, j in combinations(scans, 2):
        if name == "Bob" and i <= 8 < j:
            continue
        if locations[name, i] == locations[name, j]:
            pairs.add((name, i, j))
    result, = (root / "results").glob(f"*-{name}-repeat.json")
    for row in load(result)["rows"]:
        i, j = row["indices"]
        assert j == i + 1 and (name, i, j) not in adjacent
        adjacent[name, i, j] = row["test"] > .5
shared = pairs.intersection(adjacent)
counts = len(pairs), len(adjacent), len(shared), sum(adjacent[k] for k in shared)
assert counts == (35, 35, 21, 15)
print("Same location, consecutive, both, registered:", counts)

for method, expected in (("gradient", 32), ("difference", 32), ("guarded", 0)):
    report = load(root / "results" / f"review-Clara-{method}.json")
    assert len(report["rows"]) == 8
    failures = 0
    for row in report["rows"]:
        h, = [x for x in headers if x["series"] == "Clara" and x["index"] == row["index"]]
        assert row["sha256"] == h["sha256"]
        p = row["predictions"]
        for defect in ("noise", "line", "common_line", "glitch", "offset", "pickup"):
            prev = p["native0"]["score"]
            for level in ("1", "3"):
                obs = p[defect + level]
                failures += obs["score"] >= prev - 1e-10
                prev = obs["score"]
                if method == "guarded" and defect in ("noise", "glitch"):
                    assert not obs["flags"]
    print(method, failures, "misses of 96")
    assert failures == expected == report["primary_misses"]
stress = load(root / "stress.json")
assert stress["noisy_blur"] > stress["native"]
print("Known failure: noisy blur outranks original", stress["noisy_blur"], stress["native"])
