from common import *
import logging; logging.basicConfig(level=logging.INFO, format='%(asctime)s %(message)s')
from tem_twin3.autoalign import AutoAligner
m, cfg = connect()
t0 = za.prepare(m, 'MgO_small_cubes', seed=12); cfg.get_value('twin.lod=meso')
keys = ['beamShift', 'c2Aperture', 'eucentricZ_um', 'rotationCentre_mrad', 'pivotX', 'pivotY', 'intensityWalk_nm', 'saAperture_um', 'objStig_nm', 'gunShift', 'gunTilt', 'defocus_nm']
print('before', {k: t0.get(k) for k in keys})
T = time.time()
al = AutoAligner(m)
res = al.run(fix=True)
print('aligner time %.1f s' % (time.time() - T))
t1 = json.loads(cfg.get_value('twin.metrics'))
print('after', {k: t1.get(k) for k in keys})
print('result', str(res)[:1500])
