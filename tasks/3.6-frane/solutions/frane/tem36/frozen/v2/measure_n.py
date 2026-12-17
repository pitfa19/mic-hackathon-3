"""The frozen measure_all.py with fewer worker processes.   python measure_n.py WORKERS RUNDIR NAME..."""
import functools, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent)); import measure_all as M
if __name__ == "__main__":
    M.ProcessPoolExecutor = functools.partial(lambda n, _: __import__("concurrent.futures").futures.ProcessPoolExecutor(n), int(sys.argv[1])); M.main(sys.argv[2], sys.argv[3:])
