import sys, glob, os, time, shutil
import numpy as np, pandas as pd
P=sys.argv[1]; OUT=sys.argv[2]; t0=time.time()
cond=pd.read_csv(P+'/conditions.csv')
def step_table(df, dt):
    df=df.sort_values(['track_id','frame'])
    g=df.groupby('track_id')
    dx=g.x_um.diff(); dy=g.y_um.diff(); df=df.assign(dr2=dx**2+dy**2, df_=g.frame.diff())
    x2=g.x_um.diff(2); y2=g.y_um.diff(2); df['dr2_lag2']=x2**2+y2**2; df['df2']=g.frame.diff(2)
    return df
rows=[]; tot_tr=tot_pt=0
mv=pd.read_csv(P+'/data/movies.csv').merge(cond,on='condition_id',suffixes=('','_c'))
for _,m in mv.iterrows():
    d=step_table(pd.read_parquet(f"{P}/data/tracks/{m.movie_id}.parquet"), m.dt_s)
    tot_tr+=d.track_id.nunique(); tot_pt+=len(d)
    s1=d[d.df_==1]; s2=d[d.df2==2]
    msd1=s1.groupby('track_id').dr2.mean(); msd2=s2.groupby('track_id').dr2_lag2.mean(); n=s1.groupby('track_id').size()
    ok=n[n>=20].index
    D1=(msd1/(4*m.dt_s)).reindex(ok); Dc=((msd2-msd1)/(4*m.dt_s)).reindex(ok)   # lag2-lag1 removes static localisation noise
    rows.append(dict(movie_id=m.movie_id,condition_id=m.condition_id,particle=m.particle,N=m.max_multivalency,dt=m.dt_s,noise=m.noise,
                     tracks=d.track_id.nunique(),points=len(d),D_lag1_median=D1.median(),D_noisecorr_median=Dc.median()))
r=pd.DataFrame(rows)
print(f"DATA: movies={len(r)} trajectories={tot_tr} points={tot_pt} conditions={r.condition_id.nunique()}  (test/ folder, 75 more movies, not downloaded)")
print("Median per-track D (um^2/s), tracks>=20 steps, per particle type:")
print(r.groupby('particle')[['D_lag1_median','D_noisecorr_median']].median().round(4).to_string())
print("Per condition:"); print(r.groupby(['condition_id','particle','N','dt','noise']).agg(movies=('movie_id','size'),tracks=('tracks','sum'),D_lag1=('D_lag1_median','median'),D_corr=('D_noisecorr_median','median')).round(4).to_string())
# labelled motion state = number of bonds (examples_bonds)
eb=pd.read_csv(P+'/examples_bonds/movies.csv').merge(cond,on='condition_id',suffixes=('','_c')); allb=[]
for _,m in eb.iterrows():
    d=step_table(pd.read_parquet(f"{P}/examples_bonds/tracks/{m.movie_id}.parquet"), m.dt_s); d['prev_b']=d.groupby('track_id').bonds.shift(1); d['dt']=m.dt_s; d['N']=m.max_multivalency; allb.append(d)
b=pd.concat(allb)
print(f"\nEXAMPLES_BONDS: movies={len(eb)} (conditions {eb.condition_id.tolist()}, N {eb.max_multivalency.tolist()}) trajectories={sum(x.track_id.nunique() for x in allb)} labelled points={len(b)}")
s=b[(b.df_==1)&(b.prev_b==b.bonds)]
tab=s.groupby('bonds').apply(lambda g: pd.Series(dict(steps=len(g), D_lag1=(g.dr2/(4*g.dt)).mean())), include_groups=False)
tab['share_of_points']=(b.bonds.value_counts(normalize=True)).reindex(tab.index); tab['D_x_bonds']=tab.D_lag1*tab.index
print("Lag-1 MSD diffusion coefficient per labelled state (bonds k):"); print(tab.round(4).to_string())
# constant-mode bonds baseline, scored with organiser score.py
mode=int(b.bonds.mode()[0]); sub=OUT+'/bonds_sub_mode'; os.makedirs(sub,exist_ok=True)
for f in glob.glob(P+'/examples_bonds/tracks/*.parquet'):
    d=pd.read_parquet(f)[['track_id','frame']]; d['bonds']=mode; d.to_csv(sub+'/'+os.path.basename(f).replace('.parquet','.csv'),index=False)
# D-threshold baseline: assign bonds from rolling-window D using per-k D table learnt on the SAME examples (in-sample, optimistic)
sub2=OUT+'/bonds_sub_rollD'; os.makedirs(sub2,exist_ok=True)
lev=tab.D_lag1.dropna()
for d in allb:
    d=d.sort_values(['track_id','frame']).copy()
    roll=d.groupby('track_id').dr2.transform(lambda x: x.rolling(15,center=True,min_periods=3).mean())/(4*d.dt)
    roll=roll.fillna(lev.iloc[0]).values
    d['bonds']=lev.index.values[np.abs(np.log(roll[:,None]+1e-9)-np.log(lev.values[None]+1e-9)).argmin(1)]
    d[['track_id','frame','bonds']].to_csv(f"{sub2}/{d.movie_id.iloc[0]}.csv",index=False)
ek=pd.read_csv(P+'/examples_kinetics/kinetics.csv'); print("\nEXAMPLES_KINETICS truth:"); print(ek.round(4).to_string(index=False))
loo=ek.copy()
for c in ['kon','koff','kdig','D_anchor']: loo[c]=[ek[c].drop(i).median() for i in ek.index]
loo.to_csv(OUT+'/params_loo_median.csv',index=False)
print(f"mode bonds = {mode}; wall {time.time()-t0:.1f}s")
