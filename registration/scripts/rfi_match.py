"""Run from registration/. All positions are row, column at matching resolution."""
import sys
from pathlib import Path
import numpy as np
import mrcfile
import tifffile
from skimage.feature import match_template
from skimage.transform import resize
from scipy.ndimage import gaussian_filter
sys.path.insert(0, str(Path("repo_rfi/src").resolve()))
from hackathon_alignment.compare import compare_structural_similarity_2d as ssim

def match(field, template, angles, invert=False):
    best = None
    for k in angles:
        t = np.rot90(template,k)
        scores = match_template(field,t)
        objective = abs(scores) if invert else scores
        y,x = np.unravel_index(objective.argmax(),scores.shape)
        if best is None or objective[y,x] > best[0]:
            sign = -1 if scores[y,x]<0 and invert else 1
            patch = field[y:y+t.shape[0],x:x+t.shape[1]]
            best = (objective[y,x],k,y,x,sign,patch,sign*t)
    return best

def report(result):
    score,k,y,x,sign,patch,t = result
    print(f"rot_ccw={90*k} sign={sign} top_left=({y},{x}) NCC={score:.6f} RFI_SSIM={ssim(patch.copy(),t.copy()):.6f}")

def et(folder):
    p = next(Path("data",folder).glob("*.mrc"))
    with mrcfile.open(p,header_only=True) as f:
        h = f.header
        assert h.mode == 2 and h.mapc == 1 and h.mapr == 2
        offset = 1024+int(h.nsymbt)
        ny,nx = int(h.ny),int(h.nx)
        nz = min(int(h.nz),(p.stat().st_size-offset)//(ny*nx*4))
        print(p, "complete planes",nz,"of",int(h.nz),"voxel A",float(f.voxel_size.x))
        return np.memmap(p,mode="r",offset=offset,dtype="<f4",shape=(nz,ny,nx)),float(f.voxel_size.x)

def multiscale():
    a,ha = et("et_high")
    b,hb = et("et_med")
    shape = tuple(round(n*ha/hb) for n in a.shape[1:])
    t = resize(a[19:49].mean(0),shape,anti_aliasing=True)
    print("high z=[19,49) template",shape)
    assert len(b)>=33
    for z in (0,8,16,24):
        field = b[z:z+9].mean(0)
        print(f"medium z=[{z},{z+9})",end=" ")
        report(match(field,t,[0]))

def crossmodal():
    root = Path("data/sxt/x")
    fields,templates = {},{}
    for slab in (10,11,15):
        for kind,pattern,dest in [("ET",f"Slab{slab}/*.tif",templates),("SXT",f"*slab{slab}-*.tif",fields)]:
            p = next((root/f"2D-cryo{kind}-Data").glob(pattern))
            raw = tifffile.imread(p)
            if raw.ndim==3:
                raw = raw.mean(axis=2,dtype=np.float32)
            # Block-average, then remove broad illumination variation.
            h,w = [n//24 for n in raw.shape]
            im = raw[:24*h,:24*w].reshape(h,24,w,24).mean((1,3),dtype=np.float64)
            if kind=="SXT":
                im[im==0] = np.median(im[im>0])
            dest[slab] = gaussian_filter(im,1)-gaussian_filter(im,6)
            print(slab,kind,(h,w))
    hits = []
    for slab,t in templates.items():
        for other,field in fields.items():
            print(f"ET={slab} SXT={other}",end=" ")
            result = match(field,t,range(4),True)
            report(result)
            hits.append((slab,other,result[0]))
    correct = sum(max((score,b) for a,b,score in hits if a==slab)[1]==slab for slab in templates)
    print(f"same-slab top-1 by absolute NCC {correct}/{len(templates)}")

{"1.6":multiscale,"1.7":crossmodal}[sys.argv[1]]()
