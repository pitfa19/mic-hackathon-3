"""dev batch: several (sample, seed) runs with the official per-specimen scoring; JSON lines to logs/batch.jsonl"""
from common import *
import za_sol as S
jobs = [a.split(':') for a in sys.argv[1:]]
m, cfg = connect(); (HERE / 'logs').mkdir(exist_ok=True)
for sample, seed in jobs:
    seed = int(seed)
    za.prepare(m, sample, seed=seed); cfg.get_value('twin.lod=meso')
    T = time.time()
    try:
        res = S.run(m, sample, str(SCRATCH / 'runs' / ('%s_%d' % (sample, seed)))); err = None
    except Exception as e:
        import traceback; res = {'images': []}; err = traceback.format_exc()[-600:]
    sec = time.time() - T
    sc = za.score_sample(m, sample, res, sec); sc['seed'] = seed; sc['error'] = err; sc['log'] = list(S.LOG)
    with open(HERE / 'logs' / 'batch.jsonl', 'a') as f: f.write(json.dumps(sc, default=str) + '\n')
    print('%-22s %3d score %.3f found %s mis %s focus %s cam %s t %.0f %s' % (sample, seed, sc['score'], sc['found'], sc['misorientation_mrad'] and round(sc['misorientation_mrad'], 2), sc['focus'], sc['camera'], sec, err or ''), flush=True)
