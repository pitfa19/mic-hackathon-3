"""budget_curve.py with GP-UCB and coordinate scan searching the volume's own lattice box (see visit_stop_lattice.py).
Executes budget_curve.py itself, after swapping visit_stop.coord_scan / gp_bo for their lattice-sized versions;
hill climb, caps, DAC conversion and protocol are untouched. On 7^3 volumes the output equals budget_curve.py's.
Run: python budget_curve_lattice.py 128 vol_20,vol_21,vol_22,vol_34  -> budget_curve_lattice_<vols>.json"""
import sys, os, runpy
from pathlib import Path
HERE = Path(__file__).resolve().parent
os.chdir(HERE)                                   # budget_curve.py writes its JSON to the working directory
import visit_stop as vs
import sem_search as ss
from visit_stop_lattice import lattice_sized


def sized(fn):
    def run(sim, **kw):
        lattice_sized(lambda s: fn(s, **kw))(sim)
    return run


vs.coord_scan, vs.gp_bo = sized(ss.coord_scan), sized(ss.gp_bo)
tag = "_" + "-".join(sys.argv[2].split(","))
plain = HERE / ("budget_curve%s.json" % tag)
keep = plain.read_bytes() if plain.exists() else None   # don't clobber an unchanged run's output
try:
    runpy.run_path(str(HERE / "budget_curve.py"), run_name="__main__")
    os.replace(plain, HERE / ("budget_curve_lattice%s.json" % tag))
finally:
    if keep is not None:
        plain.write_bytes(keep)
