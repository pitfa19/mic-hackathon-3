"""Placeholder computer voice, only for timing. Makes narration.wav from scratch.txt, each line starting with its shot (macOS `say`).
    python3 scratch_voice.py        Delete narration.wav once your own narration.m4a is in this folder."""
import pathlib, subprocess, tempfile
H = pathlib.Path(__file__).resolve().parent; L = [l.split(" | ", 1) for l in (H / "scratch.txt").read_text().splitlines() if l.strip()]
dur = lambda p: float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True, check=True).stdout)
with tempfile.TemporaryDirectory() as t:
    t = pathlib.Path(t); names = []
    for k, (shot, text) in enumerate(L):
        clip = H / ("build" if shot in ("title", "end") else "clips") / f"{shot}.mp4"; T = dur(clip)
        subprocess.run(["say", "-r", "170", "-o", str(t / f"{k}.aiff"), text], check=True); v = dur(t / f"{k}.aiff"); print(f"{shot:8s} shot {T:4.1f} s, voice {v:4.1f} s" + ("  TOO LONG" if v > T - .4 else ""))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(t / f"{k}.aiff"), "-af", "adelay=400:all=1,apad", "-t", f"{T}", "-ar", "48000", "-ac", "1", str(t / f"{k}.wav")], check=True); names.append(f"file '{k}.wav'\n")
    (t / "l.txt").write_text("".join(names)); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(t / "l.txt"), str(H / "narration.wav")], check=True)
