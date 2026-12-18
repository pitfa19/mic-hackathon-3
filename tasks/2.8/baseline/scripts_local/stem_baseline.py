import io, re, time, sys
import numpy as np, pandas as pd
from PIL import Image
t0=time.time()
tr=pd.read_parquet(sys.argv[1]+'/train.parquet'); te=pd.read_parquet(sys.argv[1]+'/test.parquet')
def parse(ans):
    lines=[l for l in ans.strip().split('\n') if l.strip()]
    a,b,c=map(float,lines[0].split()[:3]); al,be,ga=map(float,lines[1].split()[:3])
    atoms=[l.split()[0] for l in lines[2:] if re.match(r'^[A-Z][a-z]? ',l)]
    return a,b,c,al,be,ga,len(atoms)
def formula(q): return re.search(r'chemical formula is (\S+)\.',q).group(1)
for d in (tr,te):
    p=d['answer'].map(parse)
    for i,k in enumerate(['a','b','c','alpha','beta','gamma','nat']): d[k]=p.map(lambda t:t[i])
    d['formula']=d['question'].map(formula)
    d['els']=d['formula'].map(lambda f: tuple(sorted(set(re.findall(r'[A-Z][a-z]?',f)))))
def img(b,s=32):
    im=Image.open(io.BytesIO(b['bytes'])).convert('L'); return im.size, np.asarray(im.resize((s,s)),dtype=np.float32).ravel()/255
sizes=set(); Xtr=[]; Xte=[]
for d,X in ((tr,Xtr),(te,Xte)):
    for b in d['image']:
        sz,v=img(b); sizes.add(sz); X.append(v)
Xtr=np.array(Xtr); Xte=np.array(Xte)
print('train',len(tr),'test',len(te),'image sizes',sizes)
print('a train: mean %.3f std %.3f min %.2f max %.2f'%(tr.a.mean(),tr.a.std(),tr.a.min(),tr.a.max()))
print('gamma value counts (train):',tr.gamma.round().value_counts().head(5).to_dict())
print('atoms per cell (train): mean %.1f max %d'%(tr.nat.mean(),tr.nat.max()))
print('miller index strings:',tr.answer.str.extract(r'miller index is \(([^)]*)\)')[0].value_counts().head(3).to_dict())
y=te.a.values
mae=lambda p: float(np.mean(np.abs(p-y)))
print('MAE_a train-mean   : %.3f A'%mae(np.full(len(te),tr.a.mean())))
print('MAE_a train-median : %.3f A'%mae(np.full(len(te),tr.a.median())))
d2=((Xte**2).sum(1)[:,None]+(Xtr**2).sum(1)[None]-2*Xte@Xtr.T)
print('MAE_a pixel 1-NN (32x32 L2): %.3f A'%mae(tr.a.values[d2.argmin(1)]))
k=5; idx=np.argsort(d2,1)[:,:k]
print('MAE_a pixel 5-NN mean      : %.3f A'%mae(tr.a.values[idx].mean(1)))
# FFT-magnitude features (translation invariant)
def fftf(X): 
    F=np.abs(np.fft.fftshift(np.fft.fft2(X.reshape(-1,32,32)),axes=(1,2))); return np.log1p(F).reshape(len(X),-1)
Ftr,Fte=fftf(Xtr),fftf(Xte)
d3=((Fte**2).sum(1)[:,None]+(Ftr**2).sum(1)[None]-2*Fte@Ftr.T)
print('MAE_a FFT-mag 1-NN         : %.3f A'%mae(tr.a.values[d3.argmin(1)]))
# formula-aware: mean a of train rows with same element set, fallback train mean
g=tr.groupby('els').a.mean(); cover=te.els.isin(g.index).mean()
print('MAE_a same-element-set mean (fallback train mean): %.3f A, coverage %.2f'%(mae(te.els.map(g).fillna(tr.a.mean()).values),cover))
print('test ids also in train:',te.id.isin(tr.id).sum(),'| test formulas seen in train: %.2f'%te.formula.isin(tr.formula).mean())
print('wall %.1fs'%(time.time()-t0))
