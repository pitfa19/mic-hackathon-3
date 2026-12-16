from common import *
import sol
m, cfg = connect()
print('screen', m.detectors.screen.position if hasattr(m.detectors.screen,'position') else '?')
print('projector', m.optics.projector_mode, 'spot', m.optics.spot_size_index, 'int', m.optics.intensity, 'mag', m.optics.magnification.value.nominal)
print('beam stopper', m.optics.beam_stopper.insertion_state, 'blanked', m.optics.is_beam_blanked)
for name in ('C2', 'Objective', 'SA'):
    try:
        mech = m.optics.aperture_mechanisms.get_mechanism(name); print(name, mech.insertion_state, mech.aperture.name if mech.insertion_state != 'Retracted' else '')
    except Exception as e: print(name, e)
sol.set_mag(m, 21500); m.optics.focusing.tem.defocus = -30e-6
im, px = sol.shot(m, 1024, 0.5); print('img mean %.1f std %.1f min %.0f max %.0f' % (im.mean(), im.std(), im.min(), im.max()))
