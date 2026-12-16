import json,sys
for p in sys.argv[1:]:
    d=json.load(open(p))
    recs=d["hits"]["hits"] if "hits" in d else [d]
    if "hits" in d: print("TOTAL", d["hits"]["total"])
    for r in recs:
        fs=r.get("files",[])
        print(f'## {r["id"]} | {r["metadata"]["title"]} | {sum(f["size"] for f in fs)/1e6:.1f} MB | {len(fs)} files')
        for f in fs: print(f'   {f["size"]/1e6:10.2f} MB  {f["key"]}  {f["links"]["self"]}')
