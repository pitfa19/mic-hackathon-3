"""List a remote zip's contents via HTTP Range (reads only the central directory). Usage: python -I remote_zip_ls.py <url>"""
import sys, io, zipfile, urllib.request, collections, re
class R(io.RawIOBase):
    def __init__(s, url):
        s.url = url; s.pos = 0; s.n = 0
        rq = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "python-urllib"})
        s.size = int(urllib.request.urlopen(rq).headers["Content-Length"])
        T = min(s.size, 16 << 20); s.t0 = s.size - T; s.tail = s._get(s.t0, s.size - 1)
    def _get(s, a, b):
        s.n += 1
        rq = urllib.request.Request(s.url, headers={"Range": f"bytes={a}-{b}", "User-Agent": "python-urllib"})
        return urllib.request.urlopen(rq).read()
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.pos
    def seek(s, o, w=0):
        s.pos = o if w == 0 else s.pos + o if w == 1 else s.size + o; return s.pos
    def read(s, n=-1):
        if n < 0: n = s.size - s.pos
        a, b = s.pos, min(s.pos + n, s.size)
        d = s.tail[a - s.t0:b - s.t0] if a >= s.t0 else s._get(a, b - 1)
        s.pos = b; return d
r = R(sys.argv[1]); z = zipfile.ZipFile(r)
inf = [i for i in z.infolist() if not i.is_dir() and "__MACOSX" not in i.filename and ".DS_Store" not in i.filename]
print("zip bytes", r.size, "range requests", r.n, "files", len(inf), "uncompressed GB", round(sum(i.file_size for i in inf) / 1e9, 2))
c = collections.Counter(); sz = collections.Counter()
for i in inf:
    k = "/".join(i.filename.split("/")[:-1]) + "/*." + i.filename.rsplit(".", 1)[-1]; c[k] += 1; sz[k] += i.file_size
for k in sorted(c): print(f"{c[k]:5d} {sz[k]/1e6:10.1f} MB  {k}")
print("sample:", [i.filename for i in inf[:6]])
