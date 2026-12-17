"""Autonomous TEM agent for carbon-nanotube diameter distributions (task 3.6). Simulation only.

`frozen/` holds the files that were hashed before the public replay, byte for byte. Everything else here only wraps them
(paths, saved data, tables, figures). Importing this package puts `frozen/` and `frozen/v2/` on sys.path, so `import posterior` works.
"""
import hashlib, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent                      # the package folder
FROZEN = HERE / "frozen"
DATA = ROOT / "saved"
for p in (FROZEN / "v2", FROZEN):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

# sha256 of the frozen files, copied from the hash lists written before the scores were computed
FROZEN_SHA256 = {
    "agent.py": "a9b245e1878ee0a070915eeec7359561685c51248eb4637bcf3c8f8c2cef6390",
    "linefind.py": "a0caa0b7ccb38421f13e1e74cea8a8889285fd23ce2ff3c0a7ce99ddf152943b",
    "tubefit.py": "0b3ff371049691f2d5f51b7cccb6caa6542214b00aade60f0bc39ef356f619e0",
    "bundlefit.py": "0035a1924643f079850678bb8c2e97527ea5df9094aff58888bbe5959da55b03",
    "measure_all.py": "50104896ee09f38b34715b94f0a295568ba162c57fe19b12791fb339d3d75ad5",
    "posterior.py": "990bafcfc1af146f339bc3f866cc34a9a1b0936c671c37246f4a1334a6ba842b",
    "step6.py": "0ad827a7699ebf44fba1bfd16bc21b13612731ffb987bf639ae90078d99a228f",
    "estimator.py": "fdb01245217878999b73c6c0648f74b753931acfbf7f6503be37e5fb4107c6a2",
    "safe_scope.py": "9e6646764e2d000869caddfe54dfff1e09bd19b7bb493bad28174b0c454e00c4",
    "score3.py": "76e862cd59eae0dee3f4ab72fbe7c9335aac4cdde04a1bc99acf82e80d98de56",
    "v2/post2.py": "9ea634da4a231a0b20da7bc029bee67d78a00217f1b9fd3192198823509a2017",
    "v2/estimate.py": "d2d5dc85a6e330dfedbf5aa9bd846defca9a3131cca0b783ac34d5494f052e8f",
    "v2/measure_n.py": "1bfe67fa685e27a21319f7a747202208ae074c676052e02a9f1cf9e33c209247",
}


def verify_frozen():
    """(name, ok) for every frozen file."""
    return [(n, hashlib.sha256((FROZEN / n).read_bytes()).hexdigest() == h) for n, h in FROZEN_SHA256.items()]
