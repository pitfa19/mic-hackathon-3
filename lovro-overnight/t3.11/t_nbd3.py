from common import *
import sol
m, cfg = connect()
nb = sol.NBD(m); nb.setup()
cfg.get_value('twin.camlog=reset')
pat, kpx = nb.acquire()
np.save('/private/tmp/claude-501/s/406865741606/scratchpad/nbd.npy', pat)
k, I, c, rd = sol.spots(pat, kpx)
print('kpx %.4f nm^-1, centre %s disc r %d px, %d spots' % (kpx, c, rd, len(k)))
for kk, ii in sorted(zip(k.tolist(), I.tolist()), key=lambda t: -t[1])[:20]: print('  k (%.2f, %.2f) |k| %.2f  I %.0f' % (kk[0], kk[1], math.hypot(*kk), ii))
bt = json.loads(cfg.get_value('twin.mtruth'))['last']; print('truth spots', bt.get('spots'), 'radius', bt.get('radius_nm'))
print('camlog', {k_: v for k_, v in json.loads(cfg.get_value('twin.camlog'))['frames'][-1].items() if k_ in ('full_well_fraction', 'peak_rate_e_per_native_px_s', 'overexposed', 'damage_risk')})
nb.to_imaging()
