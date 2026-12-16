# Active B baselines

Run commands from active-b. Each real value below is elapsed seconds including imports. The brief maps Zenodo to Yale and the Box archive to Auburn.

## 3.1 Asylum | Synthetic smoke test only

The hosted twin requires credentials. Local tuning reduced simulated tracking error.

../_brief/problems.md lines 609 to 612 require a Discourse account and state “We will then send you a private message with your user name and password for the digital twin”. dl/smartafm/static_afm_client.py uses a requests session. The local download contains a client and site files, with no standalone simulator. scripts/smartafm_noauth.py targets smartafm.com without a key. Existing evidence only, no network replay.

    cat logs/smartafm_noauth.log
    schema() -> GET /api/me FAILED after 0.51s: TwinError: 401: Sign in first.
    image(mode='AC Mode', points=64, hold=True) -> POST /api/runs FAILED after 0.16s: TwinError: 401: Sign in first.

    /usr/bin/time -p .venv/bin/python scripts/afm_smoke.py
    synthetic heldout_lines=16 initial_gain=0.25 initial_RMSE=0.15448 tuned_gain=1.25 tuned_RMSE=0.03439 peak_force_proxy=1.01963 cap=1.02
    real 2.37

A first-order height controller selects a gain on simulated steps, then evaluates fresh lines. RMSE is root mean square tracking error. Positive height mismatch approximates force in arbitrary units. No physical force or twin performance was measured.

## 3.5 Yale | Experimental data, partial reconstruction

Sparse interpolation recovered frequency shifts with substantial residual error in the derived potential contrast.

dl/tipvoxel/TipVoxel/README.md identifies dl/zenodo/CoPc_Current_FrequencyShift_clean.h5 as the experimental source. Direct equilibrium data, central crop, every other grid point along each axis for trilinear interpolation.

    /usr/bin/time -p .venv/bin/python scripts/mapping.py
    shape=(41, 41, 61) sampled=13671/102541 heldout=88870 df_RMSE_Hz=0.171701 potential_contrast_relative_L2=0.921972
    real 0.42

Frequency error excludes sampled points. For a small-amplitude approximation, subtract the lateral mean at each height and integrate twice from the far boundary with zero integration constants. Relative L2 divides the full-grid error norm by the dense proxy norm. This tests a scaled contrast proxy only. The mean is a crude background estimate. Absolute energy, apex separation, scanner dynamics and uncertainty remain unverified.

## 3.10 Auburn | Public validation subset

The supplied online detector missed half the degradation events and exceeded the clean false-alarm target.

dl/tip/tip.zip supplies the extracted tip_work package. Use the first validation entries in manifest order and the example threshold in tip_work/README.md. The script runs BaselineDetector.step on each trace and retrace pair through the supplied local row reader. Labels are read only after prediction.

    PYTHONPATH=tip_work/code /usr/bin/time -p .venv/bin/python scripts/wear.py
    val=20 tau=0.5000257179162494 false_alarms=1/6 valid=7 premature=0 missed=7 penalized_lines_mean=308.643 median=184.0
    real 42.82

The detector tracks changes in apparent tip radius. evaluation.metrics.latency charges missed or early alarms the remaining lines after onset. The clean false-alarm limit in tip_work/CHALLENGE.md is 5%. This subset uses a fixed example threshold without recalibration. Detection only, no tip reconstruction or blind scoring.
