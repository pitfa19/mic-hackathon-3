import os, sys
TV = "/Users/lovroblagic/Documents/hackatons/FELMI/all/tv"
os.environ.setdefault("TEMVIEW_ROOT", TV + "/TEM-view")
sys.path.insert(0, TV + "/TEM-view-hackathon-2026/kit")
D = TV + "/TEM-view-hackathon-2026/challenges/01-twin-vs-reality/data/mystery-A"
import temview_kit as tk
