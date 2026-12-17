"""Harder simulators for review of 1.13. Reuses frozen sim_data internals; only the recipe/geometry changes.
Variants: soft (wide blurred borders), thick (thickness gradient), wear (tip wear/contamination step during scan), similar (similar stiffness)."""
import sys, json, numpy as np
import pathlib
_H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(next(d for d in (_H.parent / 'frozen', _H.parent) if (d / 'sim_data.py').exists())))
import sim_data as S
from scipy.ndimage import gaussian_filter

def gen(variant, scenario, seed, ny=80, nx=80):
    rng = np.random.default_rng(seed)
    lab, k_true = S._make_domains(rng, ny, nx, scenario)
    # copy recipes from frozen generator
    base = {
     1:[dict(E=1.40,adh=7.5,adh_w=2.6,diss=0.40,ring=0.50,d0=3.3,h=0.0)],
     2:[dict(E=1.70,adh=4.8,adh_w=2.0,diss=0.28,ring=0.38,d0=3.1,h=0.0),dict(E=0.85,adh=10.5,adh_w=3.2,diss=0.62,ring=0.65,d0=3.7,h=12.0)],
     3:[dict(E=1.90,adh=4.2,adh_w=1.9,diss=0.22,ring=0.35,d0=3.0,h=0.0),dict(E=0.80,adh=10.8,adh_w=3.3,diss=0.65,ring=0.68,d0=3.8,h=10.0),dict(E=1.35,adh=9.2,adh_w=2.5,diss=0.18,ring=0.95,d0=3.3,h=5.0)]}[k_true]
    mats=[dict(m) for m in base]
    if variant.startswith('similar') and k_true>=2:
        fac = 0.12 if variant=='similar12' else 0.3
        keys=("E","adh","adh_w","diss","ring","d0")
        mean={k:np.mean([m[k] for m in mats]) for k in keys}
        for m in mats:
            for k in keys: m[k]=mean[k]+fac*(m[k]-mean[k])   # contrast 30% of normal
    keys=("E","adh","adh_w","diss","ring","d0")
    params={k:np.zeros((ny,nx)) for k in keys}; topo=np.zeros((ny,nx))
    for ci,m in enumerate(mats):
        mk=(lab==ci)
        for k in keys: params[k][mk]=m[k]
        topo[mk]=m["h"]*(0.4 if variant.startswith('similar') else 1.0)
    topo+=8.0*S._smooth_field(rng,ny,nx,10.0)+rng.normal(0,0.5,(ny,nx))
    if k_true>=2:
        sig = 3.0 if variant=='soft' else 0.9
        for k in keys: params[k]=gaussian_filter(params[k],sig,mode='nearest')
        topo=gaussian_filter(topo,sig if variant=='soft' else 0.8,mode='nearest')
    yy,xx=np.mgrid[0:ny,0:nx]
    if variant=='thick':   # film thickness gradient: stiffness and adhesion drift smoothly across the map (substrate effect), same for every material
        g=(xx/nx-0.5)*0.9+(yy/ny-0.5)*0.4
        params['E']=params['E']*(1+0.45*g); params['adh']=params['adh']*(1-0.35*g)
        topo+=15*g
    if variant=='wear':    # tip contamination step at ~45% of rows + slow decay afterwards
        r=yy/ny; step=(r>0.45).astype(float); decay=np.clip(r-0.45,0,None)
        params['adh']=params['adh']*(1-0.35*step-0.25*decay)
        params['E']=params['E']*(1-0.20*step-0.15*decay)
        params['diss']=params['diss']*(1+0.3*step); params['ring']=params['ring']*(1+0.25*step)
    for k in keys:
        rel=0.04 if k!='adh' else 0.05
        params[k]=np.clip(params[k]*(1+rng.normal(0,rel,(ny,nx))),0.05,None)
    noise=0.30; sc=0.2; rd=0.2
    Fa,da,ta=S._synthesize_curves(rng,params,topo,noise_nN=noise,row_drift_adh=rd,slope_coupling=sc,bad_frac=0.006,pass_asym=1.0,shift_x=0)
    Fb,db,tb=S._synthesize_curves(rng,params,topo,noise_nN=noise,row_drift_adh=rd,slope_coupling=sc,bad_frac=0.006,pass_asym=-1.0,shift_x=2)
    meta=dict(name=f"HARD_{variant}_{scenario}_{seed}",kind="wavemode",pass_mode="fb",k_true=int(k_true),k_N_m=4.0,scan_nm=5000.0,n=150,is_shuffled=False)
    return dict(name=meta["name"],kind="wavemode",ny=ny,nx=nx,F_a=Fa,d_a=da,topo_a=ta,F_b=Fb,d_b=db,topo_b=tb,pass_mode="fb",meta=meta,labels_true=lab,k_true=int(k_true))

PLAN=['null_flat','null_flat','k2_clean','k2_clean','k2_imbalanced_85_15','k2_imbalanced_85_15','k2_minority_3p5' ,'k3_balanced','k3_balanced','k3_minority_3pct']
