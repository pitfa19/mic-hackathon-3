# Physics B baseline runs

Run from `/Users/fabijanpitlovic/Documents/mic-hackathon-3/physics-b`. Wall time uses the real time printed by /usr/bin/time including imports. Demo hours are planning estimates for a local walkthrough. RMSE means root mean squared error against the reference.

## 2.7 Contact AFM

Faster scanning produced the largest total height error on the synthetic sample.

```sh
/usr/bin/time -p .venv/bin/python src/t27_afm_twin.py
```

Use AFMDigitalTwin.make_sample() then pass the height and stiffness arrays to scan(). The model combines parabolic tip dilation, elastic indentation, proportional-integral feedback and noise. The controller tracks a target height with assumed gains.

| Setting | Tip dilation RMSE (nm) | Total RMSE (nm) | Compute time (ms) |
|---|---:|---:|---:|
| Nominal | 0.854 | 1.156 | 5.7 |
| Blunt | 1.937 | 2.199 | 12.0 |
| Fast | 0.854 | 3.071 | 5.6 |
| High force | 0.854 | 1.989 | 5.7 |

Wall 0.07 s. Script timer 0.04 s. Estimated 1–2 h for scan comparisons and controls.

## 2.9 Laser heating

The starter package supports steady-state temperature ceilings. Pulse temperatures remain unresolved without effective heat capacity or a measured time constant.

```sh
/usr/bin/time -p .venv/bin/python -I src/t29_lumped.py dl_2.9/unz
```

At 9.2 mW the predicted steady-state rise is 163-228 K for graphene and 268-313 K for MoSe2. Zero-power maximum absolute rise is 0.000e+00 K. The 17.0 K/mW reference is fitted by construction. The model transfers bare MoSe2 conductance at 77 K to coated films at 298 K and treats beam dimensions as radii.

Wall 0.35 s. Estimated 4–6 h for a sensitivity demo. Independent transient calibration and movie analysis remain open.

## 2.10 Thermal drift

The simulated sensor correction reduced scan error on a separate heating programme.

```sh
/usr/bin/time -p .venv/bin/python src/t210_thermal_drift.py
```

A thermal network models the stage, holder and scanner. Four synthetic sensors mix these states with noise. Programme A trains a linear estimator. Programme B changes the power ramp, hold duration and peak power. The hold fixes heater power, so stage temperature can continue rising.

- Programme B X/Y/Z drift RMSE was 2.033 / 1.520 / 1.383 nm.
- Programme B scan RMSE fell from 186.192 nm to 1.399 nm (99.2% reduction).

This simulates a new scan with residual drift using the known reference. The estimator uses centered derivatives, so the result assumes offline access to sensor data. Hardware performance remains untested.

Wall 0.23 s. Script timer 0.01 s. Estimated 2–3 h for temperature control and plots of sensor traces, drift and scan maps.
