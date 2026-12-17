# Step 2 go/no-go plan

Written 16 December 2026, 23:02, before the simulator was built and before any image or error existed. Later changes are logged at the bottom with their reason.

## Verdict rule (from the approved proposal, unchanged)
- **GO** if, at one focus setting, the median absolute diameter error is at most 0.3 nm **and** at least 7 of 10 tubes are measurable, in **both** S4 and S7.
- If S4 and S7 pass but S12 or S28 fail, the verdict is "GO for thick tubes only", said plainly.
- If S4 or S7 fails at every focus, NO-GO.

## Definitions fixed here
- **Diameter:** through the outer wall's atom centres. Error = fitted minus true.
- **Measurable:** decided from the image alone. The tube signal is above the detection limit, and the fit's own 68% half-width is at most 0.5 nm.
- **Median error** is reported both over measurable tubes (used for the verdict) and over all 10, so dropped failures are visible.
- **Deciding focus:** chosen on development specimens, before the test images are fitted. All three foci are reported. A pass only at a focus I did not choose in advance is reported as that, not as a clean GO.

## Setup
- Test: S4, S7, S12, S28. 1 s, `c2` = 21.0, 512 pixels, magnification 1e5 (0.2 nm pixels), simulator seed 0.
- 10 isolated tubes each, in seeded random order, not chosen by looks or diameter. Isolated = not in a bundle, no other tube within 40 nm, at least 60 nm from its ends.
- **Main arm: the tube crosses a hole** (the agent may choose where to look, and the proposal prefers holes). **Second arm: 10 other tubes on film**, same rules. The verdict uses the hole arm; the film arm is reported beside it.
- Truth is used only to centre the view, with a random offset of up to 3 nm per axis. The stage settles 60 s with the beam off. Angle, position, bend and diameter come from the image.
- Imaging (`take_images.py`), fitting (`fit_images.py`, never opens truth) and scoring (`score_step2.py`) are separate programs.

## Tuning
Detection limit, fit length and deciding focus are set on other training specimens (S9, S15, S22, S31) and then frozen in `settings.json`. No change after the test images are fitted.

## Controls
Per specimen, 12 empty-film and 6 empty-hole views go through the same fit. Report how often it invents a tube. If more than 10% of empty-film views give a "measurable" tube, the measurements are not trusted without a better detector, whatever the errors say.

## Limits known in advance
The fit uses the same textbook optics as the simulator, with focus known exactly. Success means "possible in this simulator", not on a real microscope. Ten tubes per specimen give a rough median only.

## Changes
- 23:58 **Frozen in settings.json before any test image was taken.** Deciding focus -400 nm (best on the 80 development tubes). Detection limit = 1.1 x the strongest false signal in the development empty views: 8.1 / 8.4 / 7.6 at -60 / -150 / -400 nm. Fit length 30 nm.
- 23:58 **Change:** test specimens use simulator seed = specimen number, not 0. With one seed, empty-hole images came out identical on every specimen, so the control would have counted copies (the development empty holes are 6 independent views, not 24).
- Seen on development data: the fit's own error bars are too small (the 68% range holds the truth about 40% of the time). Not changed.

---
# Plan for steps 3 to 6 (laptop run)

Written 17 December 2026, about 00:47, before any survey image was taken and before any step 3-6 error was seen. Changes are logged at the end with their reason.

## Subsets
- **Development:** S3, S9, S12, S15, S22, S31. Everything tunable is set here (survey focus, detection limit, matching, bundle model, stop threshold). S3 and S12 have a hidden second group.
- **Frozen test:** the other 27 recipes (7 with a second group). Run once after freezing (`out/frozen36.sha256`).
- Constants learned from recipes (the 0.85, the spread, the second-group habits, the found-fraction curve) are always fitted on the other 32.
- Headline = the 27 test recipes. All 33 reported beside it.
- The eval folder is not read, imaged or scored.

## Agent loop (no truth)
`agent.py` imports `safe_scope` only. Stage positions come from one fixed list, the same for every specimen. At each: 2 x 2 um survey (covers exactly the +-1 um image-shift range), line finder, close-ups by image shift, next position. Each image and measurement is stored with the microscope clock. Truth is read only by separate `score_*.py` programs.

## Step 3: finding tubes
- **Object** = one lone tube or one bundle. It counts as present if at least 100 nm of it lies inside a surveyed view.
- **Found** = a detected line point within 15 nm of the object's axis, direction within 10 degrees.
- **GO** if at least 60 % of present objects are found (pooled over test specimens) **and** at least 80 % of detections are real objects.
- **Strong size bias** = found fractions of thin (< 2.5 nm) and thick (> 5 nm) objects differ by more than 20 points. Then the bias must be corrected in step 5, and this is said plainly. Also reported: single-walled / few-walled / many-walled, lone / bundle.

## Bundles and settling (known positions, separate from the agent)
- Bundles: at least 20 in holes or on film, from thin development specimens first. Measurable if the median error on the bundle's mean tube diameter is at most 0.3 nm. If not, report the effect on the distribution.
- Settling: the same lone tubes imaged (a) after 60 s, (b) right after a stage move, (c) after 10 s, (d) by 1 um image shift. Equal = median error within 0.05 nm of (a) and no more lost tubes than 1 in 10.

## Step 4: measuring what it found
GO if the median diameter error is at most 0.3 nm on self-found, accepted lone tubes. Also reported: 90th percentile, share worse than 0.5 nm, bundles called lone and the reverse.

## Steps 5 and 6: does it help?
- **Arms, same clock, same code, same log prior:** own images; log rule only; images of the training specimen with the nearest catalyst size; shared (pooled measurements of the other specimens, same number); average distribution of the other 32 recipes (no log); empty-hole images through the same code.
- **Primary time: 60 s** of simulated microscope time, including moves, surveys and settling. Curve at 0, 10, 20, 40, 60, 120 s.
- **Step 5 GO (development only):** own images beat the log rule on average on the 6 development recipes.
- **Step 6 PASS:** on the 27 test recipes, own images beat both the log rule and the nearest-catalyst images, each with a mean paired gain above 2 standard errors. Improved/worsened counts and a paired bootstrap range are given, and the second-group recipes separately.
- **Stop rule:** stop when the expected drop in error per second falls below a threshold set on development recipes. Reported as an extra arm (error and seconds used).

## Changes
- 01:14 **Changes while developing (S3, S9, S12, S15, S22, S31 only).** Survey = 4 tiles of 0.25 s at 10,000x and -12 um underfocus (thin tubes are invisible at the old settings). No settling, 0.5 s close-ups (settling test: equally good). Added: lines that run beside a stronger line are dropped, because thick tubes' edge fringes were counted as extra tubes. Bundle fit tries all compact stacks, not the simulator's own filling order. Measurement errors given to step 5 are widened, since the fit's own bars are too small.
- 01:31 **Scorer fix (truth side only):** the stage creeps on after every move and the sum reaches tens of nm after a minute, so the scorer looked in the wrong place and called real tubes "nothing there". It now adds the known creep. The agent is unaffected.
- 01:31 **More development changes:** survey line limit lowered for long lines (8.8) and kept for short ones (10.4), because tubes under 1.3 nm were missed (10 of 13 found). Close-up limit 7.6 -> 6.9 for the same reason; strongest false signal away from hole rims was 6.7. Forced close-ups placed on a hole rim can look like a tube (4 of 96); the loop itself masks rims. Second measurements of the same tube are dropped (thick tubes were counted up to three times). Candidates are redrawn inside the range that fits, because 12,000 even draws left too few useful ones at 100 tubes.
- 01:32 **FROZEN** (`out/frozen36.sha256`), stop threshold 0.001 nm/s. Next: all 33 specimens with new simulator seeds (2000 + number), 125 s each. No change after this, except to the scorer or the report, and only if logged here.
- 03:15 **After the frozen test, exploratory only:** bundles ignored / read as one tube (`ablate.py`), and telling the estimate that thin tubes are often missed (`explore_bias.py`, gain 0.001 nm, not adopted). Nothing was changed in the frozen code (hashes still match).
- 03:43 **Control fixed:** the forced close-ups in `control_empty.py` used another simulator seed, which also changes the tubes, so some places were not empty (this affects the 01:31 entry: "4 of 96 on a hole rim" was not established). Rerun with the same seed on S1, S17, S27: loop 0 lines in 72 surveys, forced close-ups 9 of 288 accepted.
