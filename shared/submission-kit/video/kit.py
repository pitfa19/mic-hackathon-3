# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib>=3.8", "numpy"]
# ///
"""Title card, end card and final assembly for every task video.

    uv run shared/submission-kit/video/kit.py cards 1.20
    uv run shared/submission-kit/video/kit.py assemble 1.20

assemble reads tasks/<folder>/submission/video/shots.txt (one clip per line, relative to
video/, '#' comments allowed, the words 'title' and 'end' mean the cards) and an optional
narration.{wav,m4a,mp3} in the same folder. It writes video/build/final.mp4.
"""
import json
from pathlib import Path
import subprocess
import re
import sys
import tempfile

KIT = Path(__file__).resolve().parents[1]
ROOT = KIT.parents[1]
sys.path.insert(0, str(KIT))
import mic3style as S  # noqa: E402

MAX_SECONDS = 180
W, H, FPS = S.VIDEO["width"], S.VIDEO["height"], S.VIDEO["fps"]


def task_dir(task):
    folder = ROOT / "tasks" / task
    if not re.fullmatch(r"[123]\.\d+", task) or not (folder / "task.json").is_file():
        sys.exit(f"Unknown task {task}")
    return folder / "submission"


def run(*cmd):
    subprocess.run([str(c) for c in cmd], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         check=True, capture_output=True, text=True).stdout
    return float(out.strip())


def card(lines, out, seconds):
    """lines: [(text, size, colour role)] top to bottom. Renders a still and loops it."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    S.use("video")
    fig = plt.figure()
    fig.patch.set_facecolor(S.PALETTE["paper"])
    fig.add_artist(plt.Rectangle((0.08, 0.2), 0.006, 0.6, color=S.PALETTE["ours"], transform=fig.transFigure))
    y = 0.5 + 0.06 * (len(lines) - 1)
    for text, size, role in lines:
        fig.text(0.11, y, text, fontsize=size, color=S.PALETTE[role], va="center", fontweight="bold" if size >= 48 else "normal")
        y -= 0.12
    with tempfile.TemporaryDirectory() as tmp:
        png = Path(tmp) / "card.png"
        fig.savefig(png, dpi=100)
        plt.close(fig)
        run("ffmpeg", "-y", "-loop", "1", "-i", png, "-t", seconds, "-r", FPS, "-vf", f"scale={W}:{H},format=yuv420p",
            "-c:v", "libx264", out)


def cards(task):
    sub = task_dir(task)
    info = json.loads((sub / "submission.json").read_text())
    team = json.loads((KIT / "team.json").read_text())
    names = ", ".join(m["name"] for m in team["members"])
    build = sub / "video/build"
    build.mkdir(parents=True, exist_ok=True)
    card([(f"Task {info['problem_number']}", 30, "muted"), (info["title"], 56, "ink"),
          (f"{team['team']}  ·  {names}", 26, "muted"), ("ML for Microscopy Hackathon 3  ·  Graz", 24, "muted")],
         build / "title.mp4", 5)
    repo = info["links"]["repo"]
    if not repo:
        print("links.repo is empty: rerun cards once the code lane pins it")
    card([("Code, paper and data", 30, "muted"), (repo or "repo link pending", 36, "ours" if repo else "negative"),
          (f"{team['team']}  ·  {names}", 26, "muted"), ("ML for Microscopy Hackathon 3  ·  Graz", 24, "muted")],
         build / "end.mp4", 8)
    print(f"{build / 'title.mp4'}\n{build / 'end.mp4'}")


def assemble(task):
    video = task_dir(task) / "video"
    build = video / "build"
    build.mkdir(parents=True, exist_ok=True)
    named = {"title": build / "title.mp4", "end": build / "end.mp4"}
    shots = [s.split("#")[0].strip() for s in (video / "shots.txt").read_text().splitlines()]
    clips = [named.get(s, video / s) for s in shots if s]
    missing = [c for c in clips if not c.exists()]
    if missing:
        sys.exit("Missing clips: " + ", ".join(map(str, missing)))
    norm = []
    for i, clip in enumerate(clips):
        out = build / f"norm_{i:02d}.mp4"
        run("ffmpeg", "-y", "-i", clip, "-an", "-r", FPS, "-vf",
            f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=white,format=yuv420p",
            "-c:v", "libx264", "-crf", "18", out)
        norm.append(out)
    listing = build / "concat.txt"
    listing.write_text("".join(f"file '{p.name}'\n" for p in norm))
    silent = build / "silent.mp4"
    run("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", listing, "-c", "copy", silent)
    final = build / "final.mp4"
    voice = next((video / f"narration.{e}" for e in ("wav", "m4a", "mp3") if (video / f"narration.{e}").exists()), None)
    if voice:
        # apad keeps the picture's length when the voice ends first; -shortest then stops at the last frame.
        run("ffmpeg", "-y", "-i", silent, "-i", voice, "-filter_complex", "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,apad[a]",
            "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", final)
    else:
        silent.replace(final)
    seconds = duration(final)
    print(f"{final}  {seconds:.1f} s  narration={'yes' if voice else 'MISSING'}")
    if seconds > MAX_SECONDS:
        sys.exit(f"Video is {seconds:.0f} s, the form allows {MAX_SECONDS} s. Cut shots.")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("cards", "assemble"):
        sys.exit(__doc__)
    {"cards": cards, "assemble": assemble}[sys.argv[1]](sys.argv[2])
