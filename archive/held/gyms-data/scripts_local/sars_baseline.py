import sys, glob, time
import numpy as np, pandas as pd
R=sys.argv[1]; t0=time.time()
t=pd.read_parquet(R+'/tables/tracks_all.parquet'); s=pd.read_parquet(R+'/tables/segments_all.parquet')
tq=t[t.qc_pass]; sq=s[s.qc_pass&(s.analysis=='All')]
print(f"TABLES: tracks={len(t)} (qc_pass {len(tq)}) points(sum n_spots)={int(t.n_spots.sum())} (qc_pass {int(tq.n_spots.sum())}) movies={t.movie_id.nunique()} wells={t.well_id.nunique()}")
print(f"segments rows={len(s)}; 'All' analysis qc_pass={len(sq)}; track length median {tq.n_spots.median():.0f} points, median duration {tq.duration_s.median():.2f}s")
print("Labelled motion-state segments ('All', qc_pass):"); 
print(sq.groupby('class_final').agg(segments=('track_id','size'),points=('n_points','sum'),median_D_dcmss=('D','median'),median_conf_radius=('conf_radius','median')).round(5).to_string())
print("State occupancy (fraction of track points) for the core Calu-3 comparison:")
print(tq[tq.cell_line=='Calu-3'].groupby('variant')[['frac_immobile','frac_confined','frac_free','frac_directed']].mean().round(3).to_string())
# own MSD from raw localisations of the downloaded wells
rows=[]
for wd in sorted(glob.glob(R+'/wells/*')):
    sp=pd.concat([pd.read_parquet(f,columns=['track_id','frame','x','y']) for f in sorted(glob.glob(wd+'/spots/*.parquet'))])
    sp=sp.sort_values(['track_id','frame']); sp['idx']=sp.groupby('track_id').cumcount()+1
    g=sp.groupby('track_id'); sp['dr2']=g.x.diff()**2+g.y.diff()**2; sp['dfr']=g.frame.diff()
    sp['dr2_4']=g.x.diff(4)**2+g.y.diff(4)**2; sp['dfr4']=g.frame.diff(4)
    seg=sq[sq.track_id.isin(sp.track_id.unique())][['track_id','start_idx','end_idx','class_final','frame_interval_s','variant','well_id']].dropna(subset=['start_idx','end_idx'])
    m=sp.merge(seg,on='track_id'); m=m[(m.idx>m.start_idx)&(m.idx<=m.end_idx)]
    print(f"well {wd.split('/')[-1]}: movies={len(glob.glob(wd+'/spots/*.parquet'))} tracks={sp.track_id.nunique()} points={len(sp)} labelled steps={len(m)}")
    for st,gm in m.groupby('class_final'):
        a=gm[gm.dfr==1]; c=gm[(gm.dfr4==4)&(gm.idx-4>=gm.start_idx)]
        msd1=(a.dr2).mean(); msd4=c.dr2_4.mean(); dt=a.frame_interval_s.mean()
        rows.append(dict(well=wd.split('/')[-1],state=st,steps=len(a),D_lag1=msd1/(4*dt),D_slope_lag1to4=(msd4-msd1)/(4*3*dt),msd4_over_msd1=msd4/msd1))
print("Own MSD estimate per motion state (um^2/s). D_slope uses lags 1 and 4 so static localisation noise cancels; msd4/msd1 = 4 for free diffusion, <4 confined, >4 directed:")
print(pd.DataFrame(rows).round(5).to_string(index=False)); print(f"wall {time.time()-t0:.1f}s")
