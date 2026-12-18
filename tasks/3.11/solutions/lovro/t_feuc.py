"""dev (truth): coarse eucentric + particle centring, then fine_eucentric; truth height error before and after"""
from common import *
import za_sol as S
m, cfg = connect()
for job in sys.argv[1:]:
    sample, seed = job.split(':'); seed = int(seed)
    za.prepare(m, sample, seed=seed)
    m.optics.projector_mode = ProjectorMode.IMAGING
    m.specimen.stage.absolute_move(StagePosition(z=0.0, a=0.0, b=0.0))
    S.eucentric(m); S.centre_particle(m)
    e0 = json.loads(cfg.get_value('twin.metrics'))['eucentricZ_um'] * 1e3
    t = time.time(); dz = S.fine_eucentric(m); dt = time.time() - t
    e1 = json.loads(cfg.get_value('twin.metrics'))['eucentricZ_um'] * 1e3
    print('RESULT %-20s %d: euc error %.1f -> %.1f nm (step %.1f nm, %.0f s)' % (sample, seed, e0, e1, dz * 1e9, dt), flush=True)
