# Nanosurf tasks (1.12-1.15, 3.15-3.17): measured baseline or wall

Run date: 2026-12-14. Machine: laptop (macOS), venv `.venv` (Python 3.12, uv). Nothing outbound was sent.

**1.12 update, 17 December.** The original SharePoint and polymer findings below describe the laptop feasibility run. All 40 organizer silicon scans are now available on Karla. See the [current silicon task](../../tasks/1.12-fabijan/README.md).

## Data access (applies to 1.12-1.15)

- Organisers' repo folders 1.12, 1.13, 1.14, 1.15, 3.15, 3.16, 3.17 each hold exactly one README (981-1198 bytes). No data, no example files, no notebooks. Text is the same as `_brief/problems.md`.
- SharePoint (both folders, `Roughness silicon` for 1.12 and `Polzmer WMNMA` for 1.13-1.15): LOGIN WALL.
  - `curl` on the link: `HTTP/2 301` -> `HTTP/2 302 location: .../_layouts/15/Authenticate.aspx?Source=...` -> `302 /_forms/default.aspx?ReturnUrl=...` -> `302 https://login.microsoftonline.com:443/3ee641b7-518a-4953-89cb-ba161d09a612/oauth2/authorize?...` -> 200, page title `Sign in to your account`.
  - `&download=1` variant: same 301 into the same Authenticate.aspx chain.
  - `_layouts/15/download.aspx?UniqueId=...` and `?SourceUrl=...`: `HTTP/2 302` to `Authenticate.aspx`.
  - REST `_api/web/GetFolderByServerRelativeUrl(...)/Files`: `HTTP/2 403`, body `{"odata.error":{"code":"-2147024891, System.UnauthorizedAccessException","message":{"lang":"de-DE","value":"Attempted to perform an unauthorized operation."}}}`.
  - `guestaccess.aspx?docid=...&e=...`: 200 with error page `Fehler ... Fehler in der URL.`
  - The links are `/:f:/r/` (direct resource links for signed-in tenant members), not anonymous share links (`/:f:/g/` or `/:f:/s/`). The organisers must reshare as "Anyone with the link" or we must ask Nanosurf.
  - Note: `_brief/link_status.json` marks both links "200". That 200 is the Microsoft sign-in page, not the data.
- REAL DATA FOUND ELSEWHERE: the `nanosurf` PyPI package (2.0.7, MIT) ships one real WaveMode NMA measurement of an SBS-PS polymer blend:
  `.venv/lib/python3.12/site-packages/nanosurf/apps/wavemode_nma_analysis/example_data/SBS-PS_example_data.nhf` (14,794,600 bytes, HDF5).
  100 x 100 pixels, 10 um x 10 um, forward + backward segments, 150 samples per force curve (20,000 curves total), plus topography forward/backward. No contact-point labels, no material labels.
  This is the same measurement type as the blocked `Polzmer WMNMA` folder, so 1.13, 1.14, 1.15 run on real data. It is a polymer, not silicon, so 1.12 has no real silicon image.

## nanosurf PyPI package (applies to 3.15-3.17)

- `nanosurf` 2.0.7 = meta package for `nanosurf-core`, `nanosurf-utils`, `nanosurf-apps`. Installs on macOS (40 s).
- PyPI README: "To use the Python interface to remotely control a Nanosurf AFM, a running Nanosurf Studio or Nanosurf MobileS session is required." Platform table: "Studio or MobileS functionality via Python: Windows yes, Linux no, macOS no. Reading and analysing measurement data: all three."
- On this Mac: `from nanosurf.studio import Studio` -> `ModuleNotFoundError: No module named 'lupa'`; `from nanosurf.com_proxy import SPM` -> `ModuleNotFoundError: No module named 'pythoncom'`. `nanosurf/__init__.py` imports `studio`, `com_proxy`, `spm_app` only `if platform.system() == "Windows"`.
- No simulator inside the Python package. The only simulation hook is on the Studio side: `Studio.connect(session, context, host="127.0.0.1", port=33030)` docstring mentions `simulated controller "91-01-000"`, i.e. a simulated controller inside the Windows Nanosurf Studio application (proprietary, not on PyPI). `mobiles/manager_mock.py` is a unit-test mock of a COM object, not an instrument simulator.
- Offline part that works everywhere: `nanosurf.utils.io.nhf_reader` / `nid_reader` (file readers) and the `wavemode_nma_analysis` app.


## Offline runs

Run from `nanosurf/`. The `real` line gives elapsed seconds including imports. Internal wall timers start after imports. Demo estimates cover offline visualization and explanation only.

### 1.12 Image quality

Real polymer trace and retrace agree less after controlled degradation. Average the horizontal and vertical first-difference correlations after adding fixed-seed Gaussian pixel noise and row offsets to the retrace. The original scan has unknown noise. Silicon and tip wear remain untested. Demo estimate 2–3 h.

```text
$ /usr/bin/time -p .venv/bin/python t112_quality.py
polymer (100, 100) trace/retrace height correlation 0.964547
added pixel/row sigma nm 0/0  gradient agreement 0.808623
added pixel/row sigma nm 1/0  gradient agreement 0.807527
added pixel/row sigma nm 5/0  gradient agreement 0.772651
added pixel/row sigma nm 5/5  gradient agreement 0.757369
real 0.19
user 0.13
sys 0.05
```

### 1.13 Force segmentation

The best silhouette (cluster separation relative to within-cluster spread) narrowly favors four groups. The Gaussian mixture information criterion favors the search ceiling. Neither establishes the material count. The two-group map shows spatial structure above shuffled chance. Demo estimate 2–4 h.

```text
$ /usr/bin/time -p .venv/bin/python t113_segment.py
curves 10000 finite 10000
k  GMM_BIC      KMeans_silhouette
1      83927.3 nan
2      46534.6 0.5762
3      32971.3 0.5754
4      31489.4 0.5769
5      28592.8 0.4809
6      27917.0 0.4616
7      27358.6 0.3020
8      14530.3 0.2751
k chosen by GMM BIC (argmin): 8 | k chosen by k-means silhouette (argmax): 4
k=2: area fractions [0.523 0.477] | 4-neighbour label agreement 0.854 (shuffled-map chance 0.502)
   cluster 0 feature means: {'fmax_nN': np.float64(10.121), 'adhesion_nN': np.float64(3.876), 'width_smp': np.float64(23.111), 'dissipation': np.float64(33.792), 'slope_nN_per_nm': np.float64(-7.029)}
   cluster 1 feature means: {'fmax_nN': np.float64(10.374), 'adhesion_nN': np.float64(15.199), 'width_smp': np.float64(26.651), 'dissipation': np.float64(242.33), 'slope_nN_per_nm': np.float64(-2.022)}
k=4: area fractions [0.463 0.43  0.053 0.054] | 4-neighbour label agreement 0.746 (shuffled-map chance 0.411)
k=8: area fractions [0.213 0.16  0.035 0.039 0.289 0.132 0.047 0.086] | 4-neighbour label agreement 0.383 (shuffled-map chance 0.185)
wall 3.5s
real 4.71
user 10.78
sys 12.72
```

### 1.14 Force reconstruction

Linear interpolation at the higher sampling rate gives the smallest median RMSE (root mean square error across all samples) relative to each curve's range. The nominal quarter rate rounds to 38 points. Retained samples count toward the error calculation. Byte counts assume int16 storage. Demo estimate 1–2 h.

```text
$ /usr/bin/time -p .venv/bin/python t114_reconstruct.py
curves 10000 x 150 samples | median curve range 19.38 nN | median baseline std 0.674 nN = 3.20% of range (noise floor)
keep  pts  method  RMSE/range mean  median  p95   | |dFmax|/range med  |dAdhesion|/range med | bytes kept
0.10   15  linear    8.06%    5.81%   14.13% |   0.15%    4.73% | 30/300 (int16)
0.10   15  cubic     7.97%    5.67%   15.16% |   0.29%    4.16% | 30/300 (int16)
0.25   38  linear    4.65%    2.68%    9.62% |   0.57%    1.35% | 76/300 (int16)
0.25   38  cubic     5.52%    3.03%   11.97% |   0.28%    1.39% | 76/300 (int16)
wall 0.2s
real 0.62
user 0.46
sys 0.13
```

### 1.15 Contact detection

Paired scan positions agree more often than shuffled positions. Detect the first sustained rise above the initial quarter's mean plus four standard deviations through the force peak. Compare corresponding raster indices without flipping, consistent with the height correlation in 1.12. Exclude missing pairs. This measures timing repeatability, with no labeled contact accuracy. Demo estimate 2–4 h.

```text
$ /usr/bin/time -p .venv/bin/python t115_contact.py
Forward detected 10000 / 10000 median index 59.0
Backward detected 9998 / 10000 median index 59.0
total 20000 threshold 4 baseline SD for 3 samples
paired n=9998 mean_abs=3.2524 median=2.00 p95=10.00 samples within_2=55.5011%
shuffled n=9998 mean_abs=5.2577 median=5.00 p95=12.00 samples within_2=34.1068%
real 0.19
user 0.13
sys 0.05
```

### 3.15, 3.16, 3.17 Synthetic checks

- 3.15 A first-order tracker lags more as speed increases. Model time and height use arbitrary units. Demo estimate 2–3 h.
- 3.16 A shrinking grid finds an isolated noisy Gaussian bump near an optical estimate. Contacts include repeated samples. No claim of optimality. Demo estimate 2–4 h.
- 3.17 Triangulate irregular vertical-wall samples in the y,z plane and pick the triangle centroid farthest from measured points. Wall error measures absolute x deviation from the analytic surface. Demo estimate 4–6 h.

All share one timed process. Hardware and Studio access remain outstanding.

```text
$ /usr/bin/time -p .venv/bin/python t315_317_smoke.py
3.15 speed=1 time=512 tracking_RMSE=0.035505
3.15 speed=2 time=256 tracking_RMSE=0.090242
3.15 speed=4 time=128 tracking_RMSE=0.185074
3.15 speed=8 time=64 tracking_RMSE=0.327249
3.16 trials=100 contacts/trial=36 mean_error=0.40889 p95=0.63415 within_1=100.00%
3.17 points=300 triangles=583 next_xyz=[0.009206 0.144483 0.279698] nearest_gap=0.078204 wall_error=0.001250
real 0.17
user 0.14
sys 0.02
```

