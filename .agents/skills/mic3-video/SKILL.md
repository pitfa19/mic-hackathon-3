---
name: mic3-video
description: Make the 2-minute AlphaXiv-style explainer video for a MIC Hackathon 3 submission (storyboard, animations, cards, narration, assembly). Use when making, editing, timing or checking a task's video.
---

# MIC Hackathon 3 explainer video

For a private black-background method explainer, follow [mic3-explainer](../mic3-explainer/SKILL.md) instead.

For the submission package, load `mic3-submission` first. Its Evidence rules bind every number on screen, and `submission.json` must be frozen before this lane starts.

## The style

An AlphaXiv-style **explainer**: animated scientific visuals on a white background with the owner's voice over them, no face camera. Motion carries the explanation: data appears, the method acts on it step by step, the result builds up as a comparison. One idea per shot. Real microscopy data from the task is on screen in the first 25 seconds. The headline number appears large, in the `highlight` colour, next to its baseline. Every task uses the same palette, type, title card and end card from `shared/submission-kit/`, so the team's videos read as one series.

Specs: 1920x1080, 30 fps, H.264 with AAC, loudness -16 LUFS (the kit sets all of these). Length about 2:00, hard cap 3:00. Narration runs at about 150 words per minute, so 2:00 is about 300 words.

## Steps

Work in `tasks/<id>-<owner>/submission/video/`.

1. **Storyboard.** Fill `storyboard.md`: one row per shot with time, visual, on-screen text and the source file of every number. Keep the beat order (title, problem, approach, result, limits, end). The Narration column is the owner's. Done when every on-screen number has a source.
2. **Scenes.** Write `scenes.py` that renders one mp4 per storyboard shot into `clips/`, using `matplotlib.animation` with `FFMpegWriter(fps=30)` after `mic3style.use("video")` (import it from `shared/submission-kit/`). Reuse the data and drawing code of `paper/figures/make.py` so paper and video show the same results. Run it with `uv run --with matplotlib --with numpy python3 scenes.py`. Each clip lasts as long as its storyboard row.
3. **Cards.** `uv run shared/submission-kit/video/kit.py cards <id>` writes `build/title.mp4` and `build/end.mp4` from `submission.json` and `shared/submission-kit/team.json`.
4. **Order.** List the clips in `shots.txt`, between `title` and `end`.
5. **Scratch voice.** Until the owner records, time the cut against a synthetic track: put the storyboard's on-screen text in `scratch.txt`, then `say -f scratch.txt -o scratch.aiff && ffmpeg -y -i scratch.aiff narration.wav`. The owner's own recording replaces it as `narration.m4a` (or `.wav`, `.mp3`), and the scratch `narration.wav` is deleted then.
6. **Assemble.** `uv run shared/submission-kit/video/kit.py assemble <id>` writes `build/final.mp4` and prints its length. Retime shots until the length is between 1:50 and 2:30.
7. **Watch it.** Grab one frame per beat (`ffmpeg -ss <t> -i build/final.mp4 -frames:v 1 /tmp/<id>-<t>.png`), look at each image, and fix unreadable text, overlaps and empty frames. Done when every beat frame shows its storyboard row legibly.
8. **Hand over.** The owner uploads `build/final.mp4` to YouTube as Unlisted, titled `MIC Hackathon 3 · Task <id> · <title>`, and puts the link in `submission.json` `links.video`. Commit `storyboard.md`, `scenes.py`, `shots.txt` and `scratch.txt`. Rendered video and audio stay out of Git.
