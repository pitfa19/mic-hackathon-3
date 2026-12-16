"""Fetch selected members of a remote zip using a few large HTTP range requests.
usage: sparse_fetch.py URL DEST_DIR PREFIX [PREFIX...]   (PREFIX matched with startswith on member name)"""
import sys, os, time, zipfile, urllib.request
from remotezip import RemoteZip
url, dest, prefixes = sys.argv[1], sys.argv[2], tuple(sys.argv[3:])
UA = {"User-Agent": "curl-research-client"}
t0 = time.time()
with RemoteZip(url, headers=UA) as z:
    infos = sorted(z.infolist(), key=lambda i: i.header_offset)
    start_dir = z.start_dir
req = urllib.request.Request(url, headers={**UA, "Range": "bytes=0-0"})
with urllib.request.urlopen(req) as r:
    total = int(r.headers["Content-Range"].split("/")[1])
ends = [i.header_offset for i in infos[1:]] + [start_dir]
want = [(i.header_offset, e, i.filename) for i, e in zip(infos, ends) if i.filename.startswith(prefixes) and not i.is_dir()]
ranges = []
for s, e, _ in want:
    if ranges and s - ranges[-1][1] <= 2_000_000: ranges[-1][1] = e
    else: ranges.append([s, e])
ranges.append([start_dir, total])
os.makedirs(dest, exist_ok=True)
sparse = os.path.join(dest, "_sparse.zip")
with open(sparse, "wb") as f:
    f.truncate(total)
    for s, e in ranges:
        req = urllib.request.Request(url, headers={**UA, "Range": f"bytes={s}-{e-1}"})
        with urllib.request.urlopen(req) as r:
            f.seek(s)
            while True:
                b = r.read(1 << 20)
                if not b: break
                f.write(b)
        print(f"range {s}-{e} {(e-s)/1e6:.1f} MB done at {time.time()-t0:.0f}s", flush=True)
with zipfile.ZipFile(sparse) as z:
    for _, _, name in want: z.extract(name, dest)
os.remove(sparse)
print(f"extracted {len(want)} files, {sum(e-s for s,e in ranges)/1e6:.1f} MB downloaded, {time.time()-t0:.0f}s")
