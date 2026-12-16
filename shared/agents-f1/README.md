# F1 agents (Frane): 3.12, 3.13, 3.19. Work in progress, no official scores yet (16 Dec, evening)

- `gui/` (3.12): `agent.py` sees screenshots only: YOLO detector + OCR + closed-loop control. The detector is not trained yet. Control logic was tested with
  `dev_oracle.py`, a development stand-in that reads the DOM; those runs are NOT scores. `collect.py` / `build_gen.py` make training screens (layout seeds >= 100000), `kaggle/gui312-train` trains.
- `factory313/` (3.13): `factory.py` lets Claude measure, write and repair skills on the twin; `skills/` run without an LLM. `center_c2_aperture`, `eucentric_height` and
  `tem_autofocus` pass 4/4 development seeds (101-104); unseen seeds not tested yet. `find_particles`, `raster_count` in progress. `start/` holds the swarm P2 autofocus and Lovro's C2 skill it began from.
- `stop319/` (3.19): specimen-held-out carbide segmenters, training on Kaggle.
