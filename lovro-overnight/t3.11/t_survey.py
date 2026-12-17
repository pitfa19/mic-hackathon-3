"""dev: survey frames with truth particle positions (camera frame) for detector work. args: sample seed mag df_um [n_frames]"""
from common import *
import za_sol as S
from mlm3 import zone_axis as Z
sample, seed, mag, df = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]) * 1e-6
nf = int(sys.argv[5]) if len(sys.argv) > 5 else 4
m, cfg = connect(); za.prepare(m, sample, seed=seed); cfg.get_value('twin.lod=meso')
m.specimen.stage.absolute_move(StagePosition(z=0.0, a=0.0, b=0.0)); S.eucentric(m)
S.set_mag(m, mag); m.optics.focusing.tem.defocus = df
sp = Z.ms.build(sample); xy0 = S.stage_xy(m); out = []
for k in range(nf):
    S.move_xy(m, xy0 + np.array([k % 2, k // 2]) * 3e-6)
    im, px = S.shot(m, 1024, 0.5)
    tr = json.loads(cfg.get_value('twin.mtruth'))['last']; cx, cy = tr['centre_nm']; fd = tr['field_nm']
    T = sp.truth(cx - fd / 2, cy - fd / 2, cx + fd / 2, cy + fd / 2)
    P = [(p['material'], p['x_nm'] - cx, p['y_nm'] - cy) for p in T['particles']]
    out.append(dict(im=im.astype(np.float32), px=px, P=P)); print(k, 'px %.2f nm' % (px * 1e9), P)
np.save(SCRATCH / ('survey_%s_%d_%d.npy' % (sample, seed, mag)), np.array(out, dtype=object), allow_pickle=True)
S.move_xy(m, xy0)
