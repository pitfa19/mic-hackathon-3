from common import *
import za_sol as S
sample = sys.argv[1]; seed = int(sys.argv[2]); lod = sys.argv[3] if len(sys.argv) > 3 else 'meso'
m, cfg = connect()
za.prepare(m, sample, seed=seed); cfg.get_value('twin.lod=' + lod)
T = time.time(); res = S.run(m, sample, str(SCRATCH / 'runs' / ('%s_%d' % (sample, seed))))
sec = time.time() - T
print(json.dumps(za.score_sample(m, sample, res, sec), default=str))
