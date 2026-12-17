"""Build every 1.13 table from saved JSON (no data, no re-scoring).  python3 tables.py [saved_dir] -> results/tables.md + results/tables.json

Inputs in saved/inputs: final_results.json (locked 20 records, read-only), dev_frozen_results.json (frozen code on development maps),
fresh_120.json (reviewer's 120 fresh simulated maps), hard_review.json (reviewer's harder simulators, 10 maps each).
saved/newmaps_*.json: version 2 test on new maps.  saved/cross_scan.json, saved/sbs_ps.json: from real_checks.py.
"""
import json, sys, pathlib, statistics as st
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rule

SAVED = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'saved'
J = lambda p: json.loads((SAVED / p).read_text())
final = {r['name']: r for r in J('inputs/final_results.json')}
dev = {r['name']: r for r in J('inputs/dev_frozen_results.json')}
fresh = J('inputs/fresh_120.json')
hard = J('inputs/hard_review.json')

# 10 real known-recipe maps and the independent samples they come from (maps sharing one area form one sample)
REAL10 = [('SBS-PS', dev, 'SBS-PS'), ('FV_FigS5_m01', dev, 'FigS5 pair'), ('FV_FigS5_p01', dev, 'FigS5 pair'),
          ('FV_Fig2_1730', dev, 'Fig2 pair'), ('FV_Fig2_1492', dev, 'Fig2 pair'),
          ('FV_ZeroScan', final, 'ZeroScan'), ('FV_Fig4_1493', final, 'Fig4 pair'), ('FV_Fig4_1472', final, 'Fig4 pair'),
          ('FV_Fig1_dPS', final, 'Fig1_dPS'), ('FV_Fig5_dPS', final, 'Fig5_dPS')]
METHODS = [('vpr', 'Ours, locked (VPR)'), ('otsu', 'Otsu on adhesion, always 2'), ('pass', 'Pass agreement'), ('sil', 'Silhouette'),
           ('stab', 'Resample stability'), ('gap', 'Gap statistic'), ('bic', 'BIC'), ('old4', 'Old 4 clusters')]
KEY = dict(vpr='vpr_k', otsu='k_otsu', pass_='k_pass', sil='k_sil', stab='k_stab', gap='k_gap', bic='k_bic', old4='k_old4')
KEY['pass'] = 'k_pass'

def real_rows():
    rows = []
    for mid, src, sample in REAL10:
        r = src[mid]; rows.append((mid, sample, r))
    return rows

OUT = {}; MD = []

def table(title, head, rows):
    MD.append(f'\n### {title}\n'); MD.append('| ' + ' | '.join(head) + ' |'); MD.append('|' + '---|' * len(head))
    for r in rows: MD.append('| ' + ' | '.join(str(x) for x in r) + ' |')

# ---- 1. baselines on the 10 real maps
rows10 = real_rows()
base = {}
for key, label in METHODS:
    hit = [(mid, sample, r['expected_k'] == r[KEY[key]]) for mid, sample, r in rows10]
    maps = sum(h for *_, h in hit)
    samples = {}
    for mid, sample, h in hit: samples.setdefault(sample, []).append(h)
    # a sample counts as right when all its maps are right
    ssum = sum(all(v) for v in samples.values())
    base[key] = dict(label=label, maps_right=maps, samples_right=ssum)
conf_right = [mid for mid, s, r in rows10 if r['vpr_status'] == 'confident' and r['vpr_k'] == r['expected_k']]
v2_real = {}
for mid, sample, r in rows10:
    k, lo, hi, stt = rule.apply(r); v2_real[mid] = dict(k=k, low=lo, high=hi, status=stt, outcome=rule.outcome(r['expected_k'], k, lo, hi, stt),
                                                       v1_outcome=rule.outcome(r['expected_k'], r['vpr_k'], r['vpr_low'], r['vpr_high'], r['vpr_status']))
samples_all = sorted({s for _, s, _ in rows10}, key=lambda s: [x[2] for x in REAL10].index(s))
OUT['real10'] = dict(methods=base, n_maps=10, n_samples=len(samples_all), maps_confidently_right=len(conf_right),
                     confidently_right_maps=conf_right, v2=v2_real)
table('Real maps with a known recipe: how many counts each method gets right (10 maps, 7 independent samples)',
      ['Method', 'Maps right (of 10)', 'Samples right (of 7)'], [(b['label'], b['maps_right'], b['samples_right']) for b in base.values()])
table('Per map, locked method (VPR) and version 2', ['Map', 'Sample', 'Truth', 'Ours', 'Range', 'Status', 'Otsu', 'Version 2 (post-hoc)'],
      [(mid, s, r['expected_k'], r['vpr_k'], f"{r['vpr_low']}-{r['vpr_high']}", r['vpr_status'],
        r['k_otsu'], ('not sure 1-2' if rule.fires(r) else '(unchanged)')) for mid, s, r in rows10])

# ---- 2. locked simulation numbers and frozen development numbers
def sim_stats(records, name):
    multi = [r for r in records if r['expected_k'] and r['expected_k'] > 1 and not r['is_shuffled']]
    nulls = [r for r in records if r['expected_k'] == 1 and not r['is_shuffled'] and r['name'].find('null') >= 0]
    return dict(name=name, n=len(records), multi=len(multi), nulls=len(nulls),
                multi_exact=sum(r['vpr_k'] == r['expected_k'] for r in multi),
                multi_in_range=sum(r['vpr_low'] <= r['expected_k'] <= r['vpr_high'] for r in multi),
                nulls_one=sum(r['vpr_k'] == 1 for r in nulls),
                median_ari=round(st.median([r['vpr_ari'] for r in multi if r.get('vpr_ari') is not None]), 3) if multi else None)
sim_final = [r for n, r in final.items() if n.startswith('SIM_FINAL')]
sim_dev = [r for n, r in dev.items() if n.startswith('SIM_DEV')]
OUT['sim'] = dict(locked=sim_stats(sim_final, 'locked final sim'), dev_frozen=sim_stats(sim_dev, 'dev sim (frozen code)'),
                  fresh120=sim_stats(fresh, 'reviewer fresh 120'))
fresh_multi_wrong = [(r['name'], r['seed'], r['expected_k'], r['vpr_k'], r['vpr_low'], r['vpr_high'], r['vpr_status'])
                     for r in fresh if r['vpr_k'] != r['expected_k']]
OUT['sim']['fresh120_misses'] = fresh_multi_wrong
dev_real = [dev[m] for m in ('SBS-PS', 'FV_FigS5_m01', 'FV_FigS5_p01', 'FV_Fig2_1730', 'FV_Fig2_1492')]
OUT['dev_real'] = dict(maps=len(dev_real), exact=sum(r['vpr_k'] == r['expected_k'] for r in dev_real),
                       otsu_exact=sum(r['k_otsu'] == r['expected_k'] for r in dev_real),
                       found_both_minorities='see sim: dev k2_minority_1p5 and 3p5 both returned 2')
table('Simulated maps, same frozen code', ['Set', 'Maps', 'Multi-material exact', 'Truth in range', 'Nulls = 1', 'Median ARI'],
      [(v['name'], v['n'], f"{v['multi_exact']}/{v['multi']}", f"{v['multi_in_range']}/{v['multi']}", f"{v['nulls_one']}/{v['nulls']}", v['median_ari'])
       for v in OUT['sim'].values() if isinstance(v, dict) and 'multi' in v])

# ---- 3. hard simulators (reviewer's maps) and new seeds, v1 and v2 side by side
def hard_stats(records, with_baselines=True):
    out = dict(n=len(records), nulls=sum(r['expected_k'] == 1 for r in records))
    for tag, fn in (('v1', lambda r: (r['vpr_k'], r['vpr_low'], r['vpr_high'], r['vpr_status'])), ('v2', rule.apply)):
        c = {'right': 0, 'unsure_in_range': 0, 'unsure_out_of_range': 0, 'confident_wrong': 0}
        for r in records:
            k, lo, hi, s = fn(r); c[rule.outcome(r['expected_k'], k, lo, hi, s)] += 1
        out[tag] = c
    out['v1_exact'] = sum(r['vpr_k'] == r['expected_k'] for r in records)
    out['v1_in_range'] = sum(r['vpr_low'] <= r['expected_k'] <= r['vpr_high'] for r in records)
    out['v2_in_range_or_right'] = sum(1 for r in records if (lambda k,lo,hi,t: lo <= r['expected_k'] <= hi)(*rule.apply(r)))
    out['v2_exact_and_committed'] = out['v2']['right']
    out['median_ari'] = round(st.median([r['vpr_ari'] if r.get('vpr_ari') is not None else 0.0 for r in records]), 3)
    out['rule_fired'] = sum(rule.fires(r) for r in records)
    out['rule_fired_on_truth_1'] = sum(rule.fires(r) and r['expected_k'] == 1 for r in records)
    out['rule_fired_on_truth_gt1'] = sum(rule.fires(r) and r['expected_k'] > 1 for r in records)
    for m, key in (('otsu', 'k_otsu'), ('silhouette', 'k_sil'), ('bic', 'k_bic'), ('gap', 'k_gap'), ('pass', 'k_pass')):
        out[f'{m}_exact'] = sum(r[key] == r['expected_k'] for r in records)
    return out
NAMES = {'soft': 'soft borders (3 px blur)', 'thick': 'thickness gradient', 'wear': 'tip wear step',
         'similar': 'similar stiffness, contrast 30 %', 'similar12': 'similar stiffness, contrast 12 %'}
OUT['hard_review'] = {k: hard_stats(v) for k, v in hard.items()}
rows = []
for k, v in OUT['hard_review'].items():
    u1 = v['v1']['unsure_in_range'] + v['v1']['unsure_out_of_range']; u2 = v['v2']['unsure_in_range'] + v['v2']['unsure_out_of_range']
    rows.append((NAMES[k], v['n'], v['v1_exact'], v['v1_in_range'], v['v1']['right'], u1, v['v1']['confident_wrong'],
                 v['v2']['right'], u2, v['v2']['confident_wrong'], v['median_ari'], f"{v['otsu_exact']} / {v['silhouette_exact']} / {v['bic_exact']} / {v['gap_exact']}"))
table("Reviewer's harder simulators (10 maps each, frozen code; rule applied afterwards)",
      ['Variant', 'Maps', 'v1 exact (any status)', 'v1 truth in range', 'v1 right and committed', 'v1 unsure', 'v1 confident+wrong',
       'v2 right and committed', 'v2 unsure', 'v2 confident+wrong', 'Median ARI', 'Otsu/sil/BIC/gap exact'], rows)

new = {}
for p in sorted(SAVED.glob('newmaps_*.json')):
    new[p.stem[len('newmaps_'):]] = json.loads(p.read_text())
OUT['newmaps'] = {k: hard_stats(v) for k, v in new.items()}
OUT['newmaps_all'] = hard_stats([r for v in new.values() for r in v]) if new else None
NN = dict(NAMES, thick_multi='thickness gradient, 2-3 materials', thick_null='ONE material with thickness gradient',
          standard='standard simulator (new seeds)', similar12='similar stiffness, contrast 12 %')
rows = []
for k, v in OUT['newmaps'].items():
    rows.append((NN.get(k, k), v['n'], v['nulls'], v['v1']['right'], v['v1']['unsure_in_range'] + v['v1']['unsure_out_of_range'], v['v1']['confident_wrong'],
                 v['v2']['right'], v['v2']['unsure_in_range'], v['v2']['unsure_out_of_range'], v['v2']['confident_wrong'], v['rule_fired'],
                 f"{v['otsu_exact']} / {v['silhouette_exact']} / {v['bic_exact']} / {v['gap_exact']}"))
if OUT['newmaps_all']:
    v = OUT['newmaps_all']
    rows.append(('ALL NEW MAPS', v['n'], v['nulls'], v['v1']['right'], v['v1']['unsure_in_range'] + v['v1']['unsure_out_of_range'], v['v1']['confident_wrong'],
                 v['v2']['right'], v['v2']['unsure_in_range'], v['v2']['unsure_out_of_range'], v['v2']['confident_wrong'], v['rule_fired'],
                 f"{v['otsu_exact']} / {v['silhouette_exact']} / {v['bic_exact']} / {v['gap_exact']}"))
table('NEW simulated maps (new seeds, frozen code): locked answer v1 and post-hoc version 2',
      ['Type', 'Maps', 'of which one material', 'v1 right', 'v1 unsure', 'v1 confident+wrong', 'v2 right', 'v2 unsure, truth in range', 'v2 unsure, truth outside', 'v2 confident+wrong', 'Rule fired', 'Otsu/sil/BIC/gap exact'], rows)

# ---- 4. rule on all saved results, beside locked numbers
chg = {'locked 20': [r['name'] for r in final.values() if rule.fires(r)], 'dev 27': [r['name'] for r in dev.values() if rule.fires(r)],
       'fresh 120': [r['name'] for r in fresh if rule.fires(r)]}
OUT['rule_on_saved'] = chg
MD.append('\nRule fires on: ' + '; '.join(f'{k}: {v or "none"}' for k, v in chg.items()))

# ---- 5. real-map extras from real_checks.py
for name in ('cross_scan', 'sbs_ps'):
    if (SAVED / f'{name}.json').exists(): OUT[name] = J(f'{name}.json')
out = HERE / 'results'; out.mkdir(exist_ok=True)
(out / 'tables.json').write_text(json.dumps(OUT, indent=1)); (out / 'tables.md').write_text('\n'.join(MD) + '\n')
print('\n'.join(MD))
