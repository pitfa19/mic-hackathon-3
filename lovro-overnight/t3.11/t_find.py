from common import *
import sol, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
m, cfg = connect()
fig, ax = plt.subplots(1, 3, figsize=(18, 6))
for a, (mag, df) in zip(ax, ((21500, -30e-6), (21500, -60e-6), (46000, -30e-6))):
    sol.set_mag(m, mag); m.optics.focusing.tem.defocus = df
    im, px = sol.shot(m, 1024, 0.5)
    sm = ndi.gaussian_filter(im, 1.5) if False else __import__('scipy.ndimage', fromlist=['x']).gaussian_filter(im, 1.5)
    lo, hi = np.percentile(sm, [0.5, 99.5]); a.imshow(sm, cmap='gray', vmin=lo, vmax=hi); a.set_title('%d df %.0f um px %.2f nm' % (mag, df * 1e6, px * 1e9)); a.axis('off')
plt.tight_layout(); plt.savefig('/private/tmp/claude-501/s/406865741606/scratchpad/find.png', dpi=55)
