"""2.8 test 1: a training-only development split grouped so that no structure family crosses it.
Reads only `id` and `question` (the input formula) of the public training file, never `answer`.
Group = element set of the formula (stricter than the reduced formula: MoS2 and Mo2S3 share a group), so neither a
formula nor a stoichiometry variant of the same elements appears on both sides. A group goes to dev when the first
two bytes of sha1(group key) map below DEV_FRAC: deterministic, independent of row order and of any answer.
Run: python make_split.py   -> split.csv (id, formula, group, split), dev_split.json (committable) and a balance check"""
import hashlib, json, re
from collections import Counter
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent
TRAIN = HERE.parent / "ext" / "c2db-stem" / "train.parquet"   # HF knc6/microscopygpt-c2db-stem @0db756fb, sha256 f42c8853...
DEV_FRAC = 0.20


def elements(formula):
    return tuple(sorted(set(re.findall(r"[A-Z][a-z]?", formula))))


def anon(formula):
    c = Counter()
    for el, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        c[el] += int(n or 1)
    return tuple(sorted(c.values()))


if __name__ == "__main__":
    d = pd.read_parquet(TRAIN, columns=["id", "question"])
    d["formula"] = d.question.str.extract(r"chemical formula is (\S+)\.")[0]
    d["group"] = d.formula.map(lambda f: "-".join(elements(f)))
    h = d.group.map(lambda g: int(hashlib.sha1(g.encode()).hexdigest()[:4], 16) / 65536)
    d["split"] = ["dev" if x < DEV_FRAC else "train" for x in h]
    d[["id", "formula", "group", "split"]].to_csv(HERE / "split.csv", index=False)
    json.dump(dict(source="HF knc6/microscopygpt-c2db-stem @0db756fb10712364f3f870e17dea2ae18442ee37 train, sha256 f42c8853b99fac8c1d114baa1621f220171a6e4ee7967cf0b0ce5538df2cdddd",
                   group_rule="sorted element set of the formula", dev_frac=DEV_FRAC,
                   dev_groups=sorted(set(d[d.split == "dev"].group)), dev_ids=sorted(d[d.split == "dev"].id)),
              open(HERE / "dev_split.json", "w"), indent=0)
    g = d.groupby("split")
    print("rows", g.size().to_dict(), "| groups", g.group.nunique().to_dict(), "| formulas", g.formula.nunique().to_dict())
    print("groups on both sides:", len(set(d[d.split == "dev"].group) & set(d[d.split == "train"].group)),
          "| formulas on both sides:", len(set(d[d.split == "dev"].formula) & set(d[d.split == "train"].formula)))
    d["anon"] = d.formula.map(anon)
    top = d.anon.value_counts().index[:8]
    print("share of each anonymous formula (dev vs train):")
    for a in top:
        print("  %-14s dev %5.1f %%  train %5.1f %%" % (a, 100 * (d[d.split == 'dev'].anon == a).mean(), 100 * (d[d.split == 'train'].anon == a).mean()))
