# What only Frane can do · task 1.13

Form deadline: **Fri 18 Dec, 05:59 Zagreb**. Team target: 04:00. Everything here is local. Nothing has been published or sent. **There is no video for this task** (dropped by decision), so the form's video link has no source and the check will always list it.

Already done: code, results, figures, tables, references, a paper PDF with empty text slots (2 pages, also with filler in all six slots), this list, `REVIEW.md` for the team. The headline is an honest one: **on real maps our count is beaten by "always answer 2"**. Please keep that in the text, see the facts below.

## Your list, in order

1. **Fill in the names.** `shared/submission-kit/team.json`: team name, surnames, emails, affiliations, roles (shared with the other tasks, agree on it first). Then replace the `TODO` names at the top of `paper/main.tex`.
2. **Write the paper text.** Open `paper/main.tex`, replace each red `\owner{...}`. There are 6 (summary, problem, approach, Fig. 1 caption, results, limits). Facts are below and above each slot in the file.
3. **Write the description** in `submission.json`, field `description`, 500 characters at most. The summary can be the same text.
4. **Check four things** nobody else can confirm:
   - `ai_tools` in `submission.json`: it says OpenAI Codex wrote and froze the first code and ran the locked test, Claude Code did the review fixes, baseline table, new-map test, figures and package. Add the tag "Claude API credits" if the team used them.
   - `prior_work`: what existed before 15 Dec 16:30. We say: the 14 Dec baseline (four k-means clusters on one map) and earlier swarm experiments; the segmentation code and its locked test came on 17 Dec. We could not confirm commit dates for the earlier swarm runs, please check.
   - The Zenodo 15326266 maps are CC BY-NC-ND 4.0: we show **numbers only, no picture and no pixel**, and no label map of them is stored (the package holds the SBS-PS example map only, MIT). The 4TU PeakForce maps are CC BY-NC-SA 4.0, numbers only. Say if you see it differently.
   - The simulator is ours and circular (see below). Decide how loudly to say it; the paper facts say it once in the summary and once in the limits.
5. **Say yes or no to publishing.** A ready copy of the public code is in `~/mic-agents/export113` (tested from a fresh copy). It goes online only after your yes. Pick a licence for our code, there is none yet.
6. **Send the form.** `python3 tools/submission.py form 1.13` prints the answers (the video link stays empty). You tick the two agreement boxes yourself.

An agent can do the steps in between: put in the links, rebuild the paper and run the check. Paper command, from `paper/`: `tectonic main.tex`. Tested with filler text: summary 60, problem 60, approach 95, Fig. 1 caption 20, results 150 and limits 90 words still fit on two pages. More than that needs a cut.

## Words used here

- **Force curve map**: one force curve per pixel while the tip taps or pushes into a polymer film. **Adhesion**: how hard the tip sticks before it lets go. **Stiffness**: how steeply the force rises when pushing.
- **Region / mechanical region**: pixels whose curves look alike. Not chemistry: two chemically different polymers can look alike, and one polymer can look like two (thickness, tip wear, edges).
- **Count with range and "not sure"**: our tool answers with a number, a range of plausible numbers and a status, "confident" or "not sure".
- **Otsu, always 2**: threshold the adhesion map in two. The trivial rule. It always says 2, so on a map with 2 materials it is right without looking.
- **Locked**: the 20 final maps were scored once with frozen code (hashes in `solutions/frane/frozen/frozen_hashes.txt`) and will not be scored again. **Version 2**: the post-hoc "not sure, 1-2" rule.
- **Post-hoc**: made after seeing a locked result. It is shown beside the locked numbers, never instead of them.
- **Independent sample**: maps of one pair (two scans or two wavelengths of the same spot) share one area. 10 real maps are 7 samples.

## Facts for each paper slot

**1. Summary and description (2-3 sentences)**
- The tool segments a force-curve map into regions and says how many mechanically different materials it holds, with a range and "not sure". Count means mechanical regions, not chemical identity.
- **Say it right next to the headline:** on 10 real maps with a known recipe (7 independent samples) the right count comes out on 7 maps (5 of 7 samples). "Always 2" is right on 9 (6 of 7), because 9 of the 10 true counts are 2.
- All 3 misses are block copolymers called "1, confident". We are better on the one-spot control and on one-material simulations.
- Truth is the recipe, not a measured label. No capture on a real AFM, one Nanosurf file only, no organizer score.
- Simulated results (8 of 8 locked, 119 of 120 fresh) are weak evidence, because our simulator builds each material from the quantities the method measures.
- Post-hoc version 2: confident wrong answers on 144 new simulated maps fall from 25 to 11, and all 20 of 20 correct one-material gradient maps become "not sure".

**2. Problem**
- Organizers (Nanosurf): capture force spectroscopy data on a real AFM, write a script that segments the map into regions and estimates the number of materials. Expected: script, map of regions, count.
- We did not use a real AFM. Data: SBS-PS example map (nanosurf package, MIT); force-volume maps of PS-LDPE and block copolymers from Wagner et al., Zenodo 15326266; PeakForce maps from Haartsen et al., 4TU.
- Hard: block copolymers have two glassy blocks with similar modulus and tip-sized domains, so mechanically they can look like one material. Thickness gradients, tip wear and scan drift can fake or hide a second region.
- Related work: classical rules for the number of clusters (Otsu, silhouette, BIC, gap statistic), all compared in Table 1. We did not survey the AFM literature, so say that. Do not write "first".

**3. Approach**
- Per curve: adhesion, stiffness, adhesion work, dissipation, ringing, curve shape. Two passes are aligned: a real forward and backward scan only for the Nanosurf example SBS-PS (1 of the 10 real maps); for the other 9 real maps the "two passes" are the even and odd rows of one scan. Features are smoothed without blurring edges.
- Candidate partitions with 2 to 6 regions are each **verified**: the two passes must agree, regions must be coherent and separable, and not explained by slope or row drift. The largest verified count wins. Output: region map, boundary uncertainty map (an uncalibrated score, not a probability), count with range and status. Shuffled pixels give "1, spatially incoherent".
- The first version of the code was written and frozen by Codex, then scored once on locked maps. All later work used the frozen code unchanged (hash checked).
- Version 2 (post-hoc): if the verdict is 1 and the 2-region candidate has pass-ARI >= 0.55, Dice >= 0.70, neighbour agreement >= 0.60, d >= 1.8 and slope and row-drift R² < 0.3, say "not sure, 1-2". The thresholds were set after seeing the locked map FV_Fig1_dPS.

**4. Fig. 1 caption (one sentence)**
- Real data, the Nanosurf example SBS-PS: height, the 2 estimated regions (55 % and 45 %), boundary uncertainty (1 % of pixels above 0.5). There is no label map for this file, the agreement with the height is visual. No picture of any Zenodo or 4TU map, by licence.

**5. Results, including the loss**
- Table 1: ours 7 of 10 maps, 5 of 7 samples; always 2: 9 and 6; pass agreement 7 and 4; silhouette 6 and 3; stability 5 and 3; gap 1 and 0; BIC 0 and 0; old four clusters 0 and 0. 6 of 10 maps confidently right; FV_Fig5_dPS counts as right but its range is 1-4.
- Misses: FV_Fig2_1730 and FV_Fig2_1492 (one area) and FV_Fig1_dPS, "1, confident". For Fig1_dPS the 2-region candidate looks as good as the accepted PS-LDPE scan (pass-ARI 0.64, Dice 0.79, neighbour agreement 0.78, d 1.95) and only the valley test rejects it. "Confident 1" is not evidence for 1: the confidence comes from three settings that share the failing gate.
- Frozen code on the development maps: 8 of 8 simulations exact, 3 of 5 real maps right. Locked simulations 8 of 8 exact, 3 of 3 nulls, median ARI 0.909 (the first report said 0.998, wrong). 120 fresh simulated maps: 119 right.
- Harder simulators (10 maps each): soft borders 8 exact, thickness gradient 9, tip wear 4, contrast 30 % 8, **contrast 12 % only 2 exact with 6 confident wrong**. "Always 2" gets 5 of 10 on each.
- Table 2 and Fig. 2, 144 new maps (seeds not used before, at least 20 per type): locked right 80, unsure 39, confident wrong 25. Version 2: 60, 73, 11. Gain: 12 % contrast 13 to 0 confident wrong. **Price: 20 of 20 correct one-material gradient maps become "not sure"**. 11 confident wrong answers remain because the rule acts only on a verdict of 1. 6 of its "not sure 1-2" answers sit on 3-material maps (truth outside). On the locked real maps it changes only Fig1_dPS (and PF_S15, truth unknown).
- SBS-PS: 2 regions, range 2-2, pass-ARI 0.865. Cross-scan ARI 0.959 on the development pair FigS5 m01/p01 (same area, two scans; numbers only). The review said 0.97, this is the recomputed value.
- Version 2 is a trade, not an improvement.

**6. Limits and next steps**
- Real maps are a weak test: 10 maps, 7 samples, 9 of 10 truths equal 2. The truth is the recipe.
- No capture on a real AFM, one Nanosurf file, `segment.py` ran on SBS-PS only. Real "repeat passes" are even and odd rows of one scan (they measure smoothness). Real maps are cut to 128 x 128.
- Block copolymers: "confident 1" three times. Two is the chemical answer for them, not the mechanical one, so "1" or "1-2" can be legitimate.
- Tip wear: mostly an honest "not sure", but median ARI 0. Contrast 12 %: confident wrong 13 of 20.
- Version 2 is post-hoc and costs the correct answer on gradient maps.
- Test that would settle it: a second Nanosurf sample with a known recipe, and independent chemical truth from Bruker AFM-IR channels (not tried, numbers only).

## Gaps and things we could not do
- No video (dropped). No capture on a real AFM. No second Nanosurf file. Related work not surveyed. Bruker AFM-IR truth not tried.
- Numbers that differ from what an earlier review or report said: median ARI of the 8 locked multi-material maps 0.909 (report: 0.998); similar-stiffness 30 % median ARI 0.83 (review: 0.80); cross-scan ARI 0.959 (review: 0.97). Everything else the review stated was reproduced.
