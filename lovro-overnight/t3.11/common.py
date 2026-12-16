import sys, os, json, math, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / 'ext' / 'MLM3_Challenges'
SCRATCH = HERE / 'scratch'                      # debug images and arrays
SCRATCH.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT))
os.environ.setdefault('EDMORE', str(HERE.parent / 'ext' / 'EDMORE'))
from mlm3 import zone_axis as za
from autoscript_tem_microscope_client.structures import StagePosition, Point, CameraAcquisitionSettings
from autoscript_tem_microscope_client.enumerations import CameraType, ProjectorMode

def connect():
    m = za.connect(); return m, m.service.autoscript.server.configuration

def set_mag(m, nominal):
    mags = list(m.optics.magnification.available_values)
    m.optics.magnification.value = min(mags, key=lambda v: abs(math.log(v.nominal / nominal)))

def shot(m, n=512, t=0.2):
    return m.acquisition.acquire_camera_image(CameraType.BM_CETA, n, t)

def truth_mis(m, cfg, sample):
    """practice only: misorientation of the object at the centre"""
    a = math.degrees(m.specimen.stage.position.a); b = math.degrees(m.specimen.stage.position.b)
    obj, d = za.object_at_centre(m, sample)
    if obj is None: return None, None, d
    mis, uvw = za.zone_misorientation(obj['R'], obj['structure'], a, b)
    return mis, uvw, d
