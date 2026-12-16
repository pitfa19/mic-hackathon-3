import sys, collections
from remotezip import RemoteZip
url = sys.argv[1]
with RemoteZip(url, headers={"User-Agent": "curl-research-client"}) as z:
    infos = z.infolist()
print("entries", len(infos), "compressed MB", sum(i.compress_size for i in infos)/1e6, "uncompressed MB", sum(i.file_size for i in infos)/1e6)
ext = collections.Counter(); extsz = collections.Counter(); top = collections.Counter()
for i in infos:
    if i.is_dir(): continue
    e = i.filename.rsplit('.',1)[-1].lower() if '.' in i.filename.split('/')[-1] else '(none)'
    ext[e]+=1; extsz[e]+=i.compress_size
    top['/'.join(i.filename.split('/')[:int(sys.argv[2])])]+=i.compress_size
for e in ext: print(f"  .{e}: {ext[e]} files, {extsz[e]/1e6:.1f} MB")
for t,s in sorted(top.items()): print(f"  {s/1e6:9.1f} MB  {t}")
