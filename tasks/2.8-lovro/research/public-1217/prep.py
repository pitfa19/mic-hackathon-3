"""2.8 prep (t2t-scaffold env, pyarrow). Reads ONLY the verified training parquet. Grouped dev split by normalized formula:
group in dev-holdout iff sha256(formula key) % 5 == 0. Writes inputs (id, formula, png) for all rows, train answers, and
holdout answers to a scorer-only file. Motif/id hash suffixes are not passed to models."""

import pyarrow.parquet as pq, pickle, re, hashlib, json
import sys

P = sys.argv[1]
h = hashlib.sha256(open(P, "rb").read()).hexdigest()
assert h == "f42c8853b99fac8c1d114baa1621f220171a6e4ee7967cf0b0ce5538df2cdddd", h
t = pq.read_table(P).to_pydict()


def fkey(q):
    c = {}
    for el, n in re.findall(
        r"([A-Z][a-z]?)(\d*)", re.search(r"formula is (\S+)\.", q).group(1)
    ):
        c[el] = c.get(el, 0) + (int(n) if n else 1)
    return c


def parse(a):
    w = a.strip().split("\n")
    lat = list(map(float, w[0].split())) + list(map(float, w[1].split()))
    return dict(
        lat=lat,
        atoms=[l.split()[0] for l in w[2:] if l.strip() and not l.startswith(".")],
    )


rows = []
for i, q in enumerate(t["question"]):
    c = fkey(q)
    k = "".join(f"{e}{c[e]}" for e in sorted(c))
    rows.append(
        dict(
            i=i,
            comp=c,
            group=k,
            hold=int(hashlib.sha256(k.encode()).hexdigest(), 16) % 5 == 0,
            png=t["image"][i]["bytes"],
        )
    )
pickle.dump(
    [{k: r[k] for k in ("i", "comp", "group", "hold", "png")} for r in rows],
    open("inputs.pkl", "wb"),
)
pickle.dump(
    {r["i"]: parse(t["answer"][r["i"]]) for r in rows if not r["hold"]},
    open("answers_train.pkl", "wb"),
)
pickle.dump(
    {r["i"]: parse(t["answer"][r["i"]]) for r in rows if r["hold"]},
    open("answers_hold_SCORER_ONLY.pkl", "wb"),
)
tr = {r["group"] for r in rows if not r["hold"]}
ho = {r["group"] for r in rows if r["hold"]}
print(
    json.dumps(
        dict(
            sha256=h,
            rows=len(rows),
            train_rows=sum(not r["hold"] for r in rows),
            hold_rows=sum(r["hold"] for r in rows),
            train_groups=len(tr),
            hold_groups=len(ho),
            overlap=len(tr & ho),
        )
    )
)
