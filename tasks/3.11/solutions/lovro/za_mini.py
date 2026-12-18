"""3.11 zone-axis HRTEM: the whole approach on one page.

Task: one nanoparticle per run. Find it, tilt the crystal so a low-index zone axis points along the beam, then take a
660 kx HRTEM image at Scherzer defocus. Score per specimen:

    found (particle within 0.25 of the field from the centre)
  x max(0, 1 - misorientation / 10 mrad)      <- the hard part: 10 mrad = 0.57 deg
  x focus  (1 - |defocus - Scherzer| / 100 nm)
  x camera (0 if the frame risks damage, 0.5 per overexposed frame)
  / (1 + seconds / 1800)

Idea: an HRTEM image can't tell you how far off the zone you are, but a nano-beam diffraction pattern (NBD) of the
particle can. Off the zone, only the reflections on the Laue circle light up. The circle's centre gives the tilt error
directly, in both directions, from one pattern. So the loop is: take a pattern, fit the circle, tilt, and repeat.

This file only lists the steps. The real code is in za_sol.py (helpers) and nbdlib.py (pattern analysis).
Run it like the official one:  python -m mlm3.zone_axis za_mini.py --seed 2026
"""
import time
import numpy as np
from za_sol import (ProjectorMode, StagePosition, eucentric, centre_particle, acquire_beam, beam_to_image_centre,
                    NBD, beam_search, coarse_search, fine_align, centre_high, hrtem, SCHERZER_M, RANDOM_ORIENTATION)


def run(microscope, sample: str, out_dir: str) -> dict:
    m, t0 = microscope, time.time()
    say = lambda s: print('%5.0f s  %s' % (time.time() - t0, s))

    # 1. Height. At the eucentric height a tilt doesn't move the particle, and an objective readout of 0 is the true
    #    focus. So step 7 can set Scherzer directly, with no autofocus.
    m.optics.projector_mode = ProjectorMode.IMAGING
    m.specimen.stage.absolute_move(StagePosition(z=0.0, a=0.0, b=0.0))
    eucentric(m); say('eucentric height')

    # 2. Find a particle. Image at 21.5 kx, then 46 kx, then 94 kx; detect blobs and move the stage to centre the
    #    nearest one.
    spot0, int0 = m.optics.spot_size_index, m.optics.intensity
    centre_particle(m); say('particle centred')

    # 3. Park a ~10 nm probe on it. Converge the beam to a crossover, map beam shift to camera pixels, and put the
    #    probe on the particle. The screen centre and the camera centre can differ by about 100 nm.
    I0, _, _ = acquire_beam(m, 94000)
    beam_to_image_centre(m, I0); say('probe on particle')

    # 4. Diffraction mode. A small spiral of probe positions stops at the first one that shows crystal discs.
    nb = NBD(m)
    beam_search(m, nb); say('crystal discs seen')

    # 5. Coarse search. Step the tilt on a 1 deg grid (+-3 deg; +-6 deg for randomly oriented powders) and keep the
    #    tilt with the most discs. That lands within about 1 deg of the zone, where the Laue fit is reliable.
    coarse_search(m, nb, span_deg=6.0 if sample in RANDOM_ORIENTATION else 3.0, step_deg=1.0)

    # 6. Fine alignment. Index the disc net (lattice basis B, origin o). Fit the Laue circle centre C to the disc
    #    intensities with a sinc^2(t*s) excitation model. Error = C + o in pixels (zero exactly on the zone).
    #    Tilt by -J^-1 (C + o), where J is a fixed calibration of pixels per radian of stage tilt. A trust region keeps
    #    each step safe. This usually converges in 3 to 5 patterns, to within 0.2 to 2 mrad.
    fine_align(m, nb); say('on zone axis')

    # 7. Image. Back to imaging; recentre at 245 kx on the particle's edge contrast; Scherzer defocus (-60.7 nm);
    #    660 kx frame with the exposure capped so the camera is never at risk.
    nb.restore(); m.optics.spot_size_index, m.optics.intensity = spot0, int0
    centre_high(m)
    m.optics.focusing.tem.defocus = SCHERZER_M
    path = hrtem(m, out_dir); say('HRTEM saved')
    return {"images": [path]}
