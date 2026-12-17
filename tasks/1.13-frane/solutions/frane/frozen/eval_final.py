"""One-shot evaluation on locked FINAL maps. Do not rerun after final scoring."""
import json, pathlib, time
import numpy as np
import data_io, sim_data, methods
from eval_dev import eval_map

out=pathlib.Path('out_final'); out.mkdir(exist_ok=True)
records=[]
truth={'FV_ZeroScan':1,'FV_Fig4_1493':2,'FV_Fig4_1472':2,'FV_Fig1_dPS':2,'FV_Fig5_dPS':2}
for mid in data_io.FINAL_REAL_IDS:
    M=data_io.load_any(mid)
    rec,P,vpr,base=eval_map(M,expected_k=truth.get(mid))
    records.append(rec)
    np.savez_compressed(out/(mid+'_regions.npz'),labels=vpr['labels'],boundary_uncertainty=vpr['uncertainty'])
    print(mid, rec['vpr_k'],rec['vpr_low'],rec['vpr_high'],rec['vpr_status'],rec['vpr_pass_ari'])
for sc in sim_data.SCENARIOS:
    M=data_io.load_sim_npz(f'sim_final/SIM_FINAL_{sc}.npz')
    shuf=sc=='k2_shuffled'; exp=1 if shuf else M['k_true']
    rec,P,vpr,base=eval_map(M,expected_k=exp,is_shuffled=shuf)
    records.append(rec)
    np.savez_compressed(out/(M['name']+'_regions.npz'),labels=vpr['labels'],boundary_uncertainty=vpr['uncertainty'])
    print(M['name'],exp,rec['vpr_k'],rec['vpr_low'],rec['vpr_high'],rec.get('vpr_ari'))
with open(out/'final_results.json','w') as f: json.dump(records,f,indent=2)
print('saved',len(records),'records',out/'final_results.json')
