---
name: mic3-explainer
description: Prepare or clarify a MIC3 method for private review as a two-page LaTeX preprint, a narrated alphaXiv-style video, or both. Use when a reader cannot explain how a hackathon result was obtained.
---

# Explain a microscopy method

Use **one real case and one decision** to teach the method. A reader should be able to predict the next step before the answer is revealed, then explain one case where the method fails.

For official packaging, follow [mic3-submission](../mic3-submission/SKILL.md). Keep this review in a fresh private directory outside the checkout. Preserve the experiment and the previous cut. The owner controls byline, final prose, recording and release. Use their words for authored material. When explicitly asked for a separate explanatory draft, label it private. Keep synthetic narration clearly identified as a guide. Deliver the requested files without uploading them.

## Build the explanation once

1. **Find the actual question.** Read the organizer brief, task record, latest report, implementation, saved parameters and independent replay. Identify what the judge receives, what the program may see at prediction time, and what is reserved for scoring. If sources disagree, inspect the executed path and disclose the discrepancy.
2. **Trace one decision.** Pick an identifiable case from the reported population. Recompute the crop, measurement or decision from saved artifacts. Keep its ID, units, coordinates, display limits and selection reason. Show input → operation → output → reference or control. Give the baseline the same case. If the task has no reference, show the competing explanation and the evidence that would distinguish it.
3. **Separate learning from use.** On a different training example show the target, what the model predicts, how it combines with the input and what error updates it. Explain how validation selected settings, then apply those settings to the running case with the answer hidden. For a rule-based solution, show the rule, its inputs and an alternative decision instead. Identify which cases actually used each method.
4. **Freeze the facts.** Reuse the same source revision, figure generator and measured values for both outputs. Record the source file and calculation for each claim. Distinguish observed, inferred and illustrative values. Separate simulation from experiment, private replay from official evaluation, and views from independent specimens. Keep unmatched cases and losses visible. State whether timing includes preparation and compare speed and accuracy to their respective baselines.

**Example from 2.5.** The original filter altered film pixels only. In the center of the iron oxide particle, the quick picture averaged 0.993. The selected method applied 40% of the learned correction. From the saved change of −0.037, the implied full correction was about −0.0924 using unrounded values. Show 0.993 − 0.037 = 0.956 before revealing the reference at 0.892. The center moved closer while fine stripes stayed faint. Only four of 17 specimen types used this network. This square illustrates the operation. The challenge score measures a different quantity.

If the reader is still lost, locate the first unexplained step. Show the intermediate image, an annotated calculation and the outcome if that step is skipped. Use a hypothetical only when clearly labeled. Avoid adding more leaderboard numbers to explain a mechanism.

## Two-page preprint

From the repository root set `S="$PWD/.agents/skills/mic3-explainer"` and `D` to an absolute, private output directory. Copy [the LaTeX starter](assets/preprint.tex) and the shared style.

```sh
mkdir -p "$D/paper/figures"
cp "$S/assets/preprint.tex" "$D/paper/main.tex"
cp shared/submission-kit/paper/mic3.sty "$D/paper/"
```

- **Page 1.** Name the action and measurement in the title. Give the question, method, matched result and principal limitation in the abstract. Use the introduction to show why the comparator fails. Explain the inputs and operation in Methods. Define technical terms on first use and translate any formula into a physical change.
- **Figure 1.** Generate `figures/method.png` from the matched case. Align the same region and intensity range across comparable panels. Give difference maps a labeled zero and separate scale. Mark the measured region consistently. Include units and a calibrated scale bar where available. Explain the operation and remaining error in the caption.
- **Page 2.** State selection and evaluation rules, then report results with a compact comparison table. Discuss a regression or null result, uncertainty and the limits of generalization. Include the runnable entry point, prior work, AI assistance, and references to the organizer task, dataset and methods. Keep confirmed author details only. Put private paths in the working notes.
- **Build and inspect.** Run `python3 "$S/scripts/paper.py" "$D/paper" "$D/check-paper" figures/method.png`. Use a fresh output directory for each build. This helper needs Python 3.9+, Tectonic and Poppler. Append any other required inputs such as `rows.tex` or `refs.bib`. Inspect both page images, including column bottoms and caption legibility. Cut repetition before changing type size. A scaffold with owner slots remains a scaffold. Hand over the rebuilt PDF and editable ZIP.

## Narrated video

Set `S` and `D` as above. Use the same case. Start with the actual visual puzzle. Show what the algorithm sees, demonstrate the missing operation, let the viewer anticipate the answer, then reveal it. End with the matched result and a failure or limit. Keep the teaching example separate from aggregate evidence. Aim for roughly two minutes with one idea per shot. For a submission cut, stay within the team's three-minute ceiling.

Use the black canvas, short white headings, thin lines, yellow focus marks and cyan quantities of the method review. Keep a diagram in place while changing one thing at a time. Tie each reveal to the spoken phrase. For movement, show the measured shift. For ranking, show the choice change. For a learned correction, show the change map. A viewer with sound off should still see the decision.

1. Copy [the renderer](assets/render.cjs) into `$D/video/`. Put scene images and one local recording per cue there. Use short spoken sentences and spell out symbols. For private guide audio, use a local voice such as Kokoro or macOS `say`. Replace guide audio with the owner's recording and rerender before release.
2. Write `video/scenes.json` as an array. This example shows the format. Replace the illustrative text and paths with the actual case and transcript. Each panel appears at a zero-based cue index. Optional `focus` is left, top, width and height as fractions of the image. Keep the same coordinates on aligned crops.

```json
[
  {
    "title": "Which pixels changed?",
    "panels": [
      {"image":"input.png", "label":"Input", "at":0, "focus":[0.375,0.375,0.25,0.25]},
      {"image":"change.png", "label":"Applied change", "at":1, "value":"−0.037"}
    ],
    "cues": [
      {"audio":"input.wav", "text":"Watch the square inside the particle."},
      {"audio":"change.wav", "text":"The correction darkens the center.", "note":"Gray means no change."}
    ]
  }
]
```

3. For the TEM review voice, prepare the same array in `script.json` without `audio` fields. With local Kokoro v1 ONNX and voice files, run `uv run --python 3.12 "$S/scripts/guide.py" "$D/video/script.json" "$MODEL" "$VOICES"`. It uses `af_heart` at 1.055 speed and prints a fresh guide JSON filename. Pass that filename to both Node commands, e.g. `node render.cjs "$GUIDE" --proof` and `node render.cjs "$GUIDE"`. Keep each version in its own video directory so review renders stay separate from owner recordings.

4. Run the following in the private video directory with Node 20+ and FFmpeg. Use the existing canvas dependency when available. Edit the copy of `draw()` for task-specific arrows, overlays, graphs or motion. Reuse variable names and colors across shots.

```sh
cd "$D/video"
npm install --no-fund --no-audit --ignore-scripts @napi-rs/canvas@1.2.1
node render.cjs --proof
node render.cjs
ffprobe -v error -show_entries stream=codec_name,width,height,avg_frame_rate,duration -of compact build/review.mp4
ffmpeg -v error -xerror -i build/review.mp4 -f null -
```

5. Inspect the proof PNGs and sample the encoded cut at the reveals. Check the first and last spoken words, label placement, caption timing and whether the viewer has time to compare. The renderer uses speech lengths for timing and produces 1080p H.264 at 30 fps, AAC targeting −16 LUFS, selectable subtitles and a separate SRT. Keep the script, audio, timeline and rendering source together privately.

Return direct links to the requested artifacts. In one plain paragraph explain the example, what improved and what remains uncertain. Identify guide audio, any incomplete authorship and any checks that could not be performed.
