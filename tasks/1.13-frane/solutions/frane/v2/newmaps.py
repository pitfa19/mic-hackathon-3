"""Version 2 test on NEW simulated maps (frozen 1.13 code, new seeds). Does not touch any locked map.

    nice -n 15 ../.venv/bin/python newmaps.py TYPE [START COUNT]    # one type, writes saved/newmaps_TYPE.json (or the folder in MIC113_OUT)

Types: similar12 similar30 wear soft thick_multi thick_null standard.
Seeds start at 20000 (reviewer used 7000-7009 and 9001-9010, development 100, locked 1.13 final 200-211 or so).
Only the saved summary fields are kept (no curves).
"""
import os, sys, json, time, hashlib, pathlib
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
HERE = pathlib.Path(__file__).resolve().parent
FROZEN = next(d for d in (HERE.parent / 'frozen', HERE.parent) if (d / 'methods.py').exists())   # packaged copy or original folder
sys.path.insert(0, str(FROZEN)); sys.path.insert(0, str(HERE))
import numpy as np
import sim_data, hard_sim, data_io, eval_dev          # frozen modules + review generator copy
from rule import candidate_fields

MULTI = ['k2_clean', 'k2_imbalanced_85_15', 'k2_minority_3p5', 'k3_balanced', 'k3_minority_3pct']
TYPES = {
    # type: (generator variant, list of scenarios, seed base)
    'similar12':   ('similar12', hard_sim.PLAN * 2, 20000),   # 4 nulls + 16 multi
    'similar30':   ('similar',   hard_sim.PLAN * 2, 21000),
    'wear':        ('wear',      hard_sim.PLAN * 2, 22000),
    'soft':        ('soft',      hard_sim.PLAN * 2, 23000),
    'thick_multi': ('thick',     (MULTI * 4)[:20],   24000),   # 20 maps with 2-3 materials
    'thick_null':  ('thick',     ['null_flat'] * 20, 25000),   # 20 one-material maps with thickness gradient
}

def frozen_ok():
    want = {}
    for line in (FROZEN / 'frozen_hashes.txt').read_text().split('\n'):
        if line.strip():
            parts = line.split(); h, n = parts[0], ' '.join(parts[1:]); want[n] = h
    alt = {n: h for n, h in want.items() if n.startswith('SANITIZED ')}      # data_io.py with data folders made configurable
    want = {n: h for n, h in want.items() if not n.startswith('SANITIZED ')}
    ok = lambda n, h: hashlib.sha256((FROZEN / n).read_bytes()).hexdigest() in (h, alt.get('SANITIZED ' + n))
    bad = [n for n, h in want.items() if not ok(n, h)]
    assert not bad, f'frozen files changed: {bad}'

def run(tname, start=0, count=None):
    frozen_ok()
    out = pathlib.Path(os.environ.get('MIC113_OUT', HERE / 'saved')) / f'newmaps_{tname}.json'; out.parent.mkdir(exist_ok=True, parents=True)
    recs = json.loads(out.read_text()) if out.exists() else []
    done = {r['seed'] for r in recs}
    if tname == 'standard':
        plan = [('standard', sc, 26000 + i * 12 + j) for i in range(2) for j, sc in enumerate(sim_data.SCENARIOS)]
    else:
        var, scs, base = TYPES[tname]
        plan = [(var, sc, base + i) for i, sc in enumerate(scs)]
    plan = plan[start:(start + count) if count else None]
    for var, sc, seed in plan:
        if seed in done: continue
        t0 = time.time()
        if var == 'standard':
            M = sim_data.generate_scenario(sc, seed=seed); M['name'] = f'STD_{sc}_{seed}'
            shuf = sc == 'k2_shuffled'; exp = 1 if shuf else M['k_true']
        else:
            M = hard_sim.gen(var, sc, seed); shuf = False; exp = M['k_true']
        rec, *_ = eval_dev.eval_map(M, expected_k=exp, is_shuffled=shuf)
        keep = dict(type=tname, scenario=sc, seed=seed, expected_k=exp, name=M['name'],
                    vpr_k=rec['vpr_k'], vpr_low=rec['vpr_low'], vpr_high=rec['vpr_high'], vpr_status=rec['vpr_status'],
                    vpr_reason=rec['vpr_reason'], vpr_pass_ari=rec['vpr_pass_ari'], vpr_ari=rec.get('vpr_ari'),
                    slope_r2_max=rec['slope_r2_max'], row_r2_max=rec['row_r2_max'], cand_summary=rec['cand_summary'],
                    k_otsu=rec['k_otsu'], k_sil=rec['k_sil'], k_bic=rec['k_bic'], k_gap=rec['k_gap'], k_pass=rec['k_pass'],
                    k_stab=rec['k_stab'], k_old4=rec['k_old4'], wall_s=round(time.time() - t0, 1))
        recs.append(keep); out.write_text(json.dumps(recs))
        print(tname, sc, seed, 'true', exp, '->', rec['vpr_k'], [rec['vpr_low'], rec['vpr_high']], rec['vpr_status'], f'{time.time()-t0:.0f}s', flush=True)

if __name__ == '__main__':
    a = sys.argv
    run(a[1], int(a[2]) if len(a) > 2 else 0, int(a[3]) if len(a) > 3 else None)
