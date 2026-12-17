# Task 1.12 · Score silicon AFM scan quality

Draft for launch approval. Proposed host is Karla. Worker selection is Claude Fable 5.2 High via the Claude API (promo) Agent SDK provider, Fast requested. Work offline on saved measurements.

## Objective

Produce a quality score for each scan that favors reproducible silicon surface detail and penalizes acquisition artifacts. Higher means better. Explain the score and its uncertainty so Fabijan can judge whether it would be a useful optimization reward on comparable scans. As a secondary output, flag patterns consistent with possible tip wear and record competing explanations. Use unresolved when the recordings cannot distinguish wear from drift, settings, feedback behavior or a different surface region.

## Inputs and comparison

- Use all 40 Nanosurf silicon files, covering Albert (8), Bob (16), Clara (8) and Diana (8). On Karla the two input directories are under /home/fpitlovic/Documents/mic3-runs/execution-20261217T1059Z in 1.12/raw and review-1.12/raw. Preserve the originals. [Organizer dataset](https://drive.google.com/drive/folders/1ALy8IA1uBxepjo69RjkSTxgJgrN24MXO)
- Read all recorded channels in both directions. Inventory signals, units, sampling, orientation and missing or unusable measurements per file. Assess what topography, deflection, scanner position, controller signals, WaveMode baseline and any other recorded channel contribute. Record how each is used or why it provides no independent evidence. Avoid treating correlated channels as independent confirmations.
- Attempt alignment on all 35 candidate same-location pairs, including the 14 nonadjacent pairs absent from the earlier registration check. Match by session, recorded location and scanner offsets. Use separate image regions to estimate and check alignment. Record overlap, residual disagreement and ambiguous pairs. Repeated features can support a quality judgment even when neither scan has an absolute quality label.
- Compute the reward using measurements available for the scan being scored. Use separate repeats to test whether higher scores track reproducible detail. Disclose any use of repeat data in fitting and distinguish that evidence from an independent check. Compare the frozen topography-only scorer with the candidate on identical scans. Show where auxiliary channels change the decision and whether the repeat supports it.
- Recheck the known counterexample in which blur followed by noise increased the old score from 0.636 to 0.751. Use controlled perturbations to explain failures alongside evidence from native silicon. No official quality or tip-wear labels have been identified. [Prior scorer and stress tests](solutions/silicon/README.md)
- Worker and reviewer load be-delusional and use Hillclimb to address the largest real reward failure against the fixed baseline. Use hillclimb verify where a local comparison is runnable. Independently replay frozen comparisons on unused cases where available. Record earlier exposure and unresolved cases. Earlier runtime, start-count and synthetic improvement targets belong to the archived runs.

## First review

Present a private coverage table across the four series, including channel availability and pair status. Show one convincing native repeat, one ambiguous or poorly aligned native pair, and the blur-plus-noise counterexample. For each native pair, show aligned forward/backward views, old and new scores, the instrument signals that support or challenge the interpretation, and uncertainty. For the counterexample, show the original and altered images on comparable scales and the change in each score. Label it as a synthetic diagnostic.

## Delivery

Provide runnable offline scoring and replay commands, one quality result per scan with component measurements and confidence, and a table accounting for all 35 repeat attempts. Report possible wear separately with its evidence and alternatives. Document reward failures and the limits of offline validation. Keep scan-derived figures private while public-use permission is pending. [Organizer brief](https://github.com/KalininGroup/2026_ML_for_Microscopy/blob/main/1.%20Data%20Analysis%20%26%20Reconstruction/1.12_Data%20quality/1.12_README.md)
