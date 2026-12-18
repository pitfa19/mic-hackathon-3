from common import *
import za_sol as S
sample = sys.argv[1]; seed = int(sys.argv[2])
m, cfg = connect(); za.prepare(m, sample, seed=seed); cfg.get_value('twin.lod=meso')
m.specimen.stage.absolute_move(StagePosition(z=0.0, a=0.0, b=0.0)); S.eucentric(m)
S.centre_particle(m); print('truth after centring', truth_mis(m, cfg, sample))
tr = json.loads(cfg.get_value('twin.mtruth'))['last']; pc = np.array(tr['centre_nm']); print('image centre', pc, 'field', tr['field_nm'])
I0, b, Jnm = S.acquire_beam(m, 94000); print('screen-centred beam');  print('I0', I0, 'beam', b, 'spot', m.optics.spot_size_index, 'bs', m.optics.deflectors.beam_shift)
S.beam_to_image_centre(m, I0); nb = S.NBD(m); pat0 = nb.acquire(); t0 = json.loads(cfg.get_value('twin.mtruth'))['last']; print('after beam_to_centre: beam offset %s nm, spots %s' % (np.round(np.array(t0['centre_nm']) - pc, 1), t0['spots'])); T = time.time(); S.beam_search(m, nb); print('search %.0f s' % (time.time() - T)); pat = nb.acquire()
t = json.loads(cfg.get_value('twin.mtruth'))['last']; print('beam truth r %.1f, offset %s nm, spots %s' % (t['radius_nm'], np.round(np.array(t['centre_nm']) - pc, 1), t['spots']))
nb.restore()
