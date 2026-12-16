from common import *
m, cfg = connect()
sample = 'MgO_small_cubes'
t0 = za.prepare(m, sample, seed=11)
print(cfg.get_value('twin.lod=meso'))
p = m.specimen.stage.position
print('start x %.2f y %.2f um a %.2f b %.2f; eucentric %.2f um' % (p.x*1e6, p.y*1e6, math.degrees(p.a), math.degrees(p.b), t0['eucentricZ_um']))
print('metrics', t0)
set_mag(m, 46000); m.optics.intensity = 0.75
t=time.time(); img = shot(m); print('46kx shot %.1fs px %.2f nm' % (time.time()-t, img.metadata.binary_result.pixel_size.x*1e9))
np.save('/private/tmp/claude-501/s/406865741606/scratchpad/z46.npy', img.data)
print('mags', [v.nominal for v in m.optics.magnification.available_values][:60])
print('cls', [v.nominal for v in m.optics.camera_length.available_values])
print('defocus readout', m.optics.focusing.tem.defocus)
