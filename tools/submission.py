"""Scaffold and check the per-task submission package. No network, no uploads.

    python3 tools/submission.py new 1.20      # create tasks/<folder>/submission/ from the kit
    python3 tools/submission.py check 1.20    # list every gap before the form is filled
    python3 tools/submission.py check --all   # every task that has a submission folder
    python3 tools/submission.py form 1.20     # print the answers in the form's order
"""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

import board

ROOT = board.ROOT
KIT = ROOT / "shared/submission-kit"
DESCRIPTION_MAX = 500
VIDEO_MAX_S = 180
PAGES_MAX = 2
TAGS = {"SEM/TEM/STEM", "SPM/AFM", "Digital Twin", "AI agents", "Valency MCP", "Claude API credits", "Student team", "Other"}
LINKS = {
    "repo": r"https://(github\.com|gitlab\.com|colab\.research\.google\.com)/\S+",
    "video": r"https://(?:(?:youtu\.be|(?:www\.)?youtube\.com)/\S+|drive\.google\.com/file/d/[A-Za-z0-9_-]+/view(?:\?\S+)?)",
    "paper": r"https://\S+",
}


def form_team():
    """Only the local worksheet and checks read contact details."""
    local = KIT / "team.local.json"
    return json.loads((local if local.exists() else KIT / "team.json").read_text())


def folder(task):
    board.require(task in board.FOLDERS, f"Unknown task {task}")
    board.require(task not in board.HOLD, f"{task} is on safety hold")
    return ROOT / "tasks" / board.FOLDERS[task] / "submission"


def template(task):
    record = json.loads((folder(task).parent / "task.json").read_text())
    team = json.loads((KIT / "team.json").read_text())
    return {
        "problem_number": task,
        "title": record["title"],
        "description": "",
        "modality_tags": ["Student team"] if team.get("student_team") else [],
        "keywords": [],
        "links": {"repo": "", "video": "", "paper": ""},
        "results_commit": "",
        "headline": {"metric": "", "baseline": None, "ours": None, "cases": "", "scorer": ""},
        "prior_work": [],
        "credits": [],
        "ai_tools": [],
        "status": "draft",
    }


def new(task):
    sub = folder(task)
    board.require(not sub.exists(), f"{sub.relative_to(ROOT)} exists already")
    info = template(task)
    team = json.loads((KIT / "team.json").read_text())
    (sub / "paper/figures").mkdir(parents=True)
    (sub / "video").mkdir()
    for name in ("mic3.sty", "refs.bib"):
        shutil.copy(KIT / "paper" / name, sub / "paper" / name)
    tex = (KIT / "paper/main.tex").read_text()
    for key, value in {"TITLE": info["title"], "TASK": task, "TEAM": team["team"],
                       "AUTHORS": ", ".join(m["name"] for m in team["members"])}.items():
        tex = tex.replace(f"@@{key}@@", value)
    (sub / "paper/main.tex").write_text(tex)
    shutil.copy(KIT / "video/storyboard.md", sub / "video/storyboard.md")
    (sub / "video/shots.txt").write_text("title\n# one clip per line, relative to this folder\nend\n")
    (sub / "submission.json").write_text(json.dumps(info, indent=2, ensure_ascii=False) + "\n")
    print(sub.relative_to(ROOT))


def pdf_pages(path):
    out = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"^Pages:\s+(\d+)", out, re.M).group(1))


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type",
                          "-of", "json", str(path)], capture_output=True, text=True, check=True).stdout
    data = json.loads(out)
    return float(data["format"]["duration"]), {s["codec_type"] for s in data["streams"]}


def gaps(task):
    """Every reason the package is not ready to submit. Empty list means ready."""
    sub = folder(task)
    if not (sub / "submission.json").exists():
        return [f"run: python3 tools/submission.py new {task}"]
    info = json.loads((sub / "submission.json").read_text())
    out = []
    text = info.get("description", "")
    if not 0 < len(text) <= DESCRIPTION_MAX:
        out.append(f"description must be 1 to {DESCRIPTION_MAX} characters (now {len(text)})")
    tags = set(info.get("modality_tags", []))
    if not tags or not tags <= TAGS:
        out.append(f"modality_tags must be a non-empty subset of {sorted(TAGS)}")
    for key, pattern in LINKS.items():
        if not re.fullmatch(pattern, info.get("links", {}).get(key, "")):
            out.append(f"links.{key} missing or unsupported {key} URL format")
    if not re.fullmatch(r"[0-9a-f]{7,40}", info.get("results_commit", "")):
        out.append("results_commit must name the commit whose numbers the paper and video use")
    head = info.get("headline", {})
    if not head.get("metric") or head.get("ours") is None or head.get("baseline") is None or not head.get("scorer"):
        out.append("headline needs metric, baseline, ours and scorer")
    for key in ("prior_work", "credits", "ai_tools"):
        if not info.get(key):
            out.append(f"{key} is empty (write 'none' explicitly if true)")
    tex = sub / "paper/main.tex"
    body = tex.read_text() if tex.exists() else ""
    if "\\owner{" in body:
        out.append(f"paper has {body.count(chr(92) + 'owner{')} unwritten \\owner{{}} prose slots")
    if "@@" in body or "TODO" in body:
        out.append("paper still has @@ placeholders or TODO")
    pdf = sub / "paper/main.pdf"
    if not pdf.exists() or pdf.stat().st_mtime < tex.stat().st_mtime:
        out.append("paper/main.pdf missing or older than main.tex (latexmk -pdf -cd paper/main.tex)")
    elif pdf_pages(pdf) > PAGES_MAX:
        out.append(f"paper has {pdf_pages(pdf)} pages, maximum {PAGES_MAX}")
    video = sub / "video/build/final.mp4"
    if not video.exists():
        out.append("video/build/final.mp4 missing (uv run shared/submission-kit/video/kit.py assemble)")
    else:
        seconds, streams = probe(video)
        if seconds > VIDEO_MAX_S:
            out.append(f"video is {seconds:.0f} s, maximum {VIDEO_MAX_S}")
        if "audio" not in streams:
            out.append("video has no narration track")
    if "TODO" in json.dumps(form_team()):
        out.append("copy shared/submission-kit/team.json to team.local.json and complete it privately")
    return out


def form(task):
    info = json.loads((folder(task) / "submission.json").read_text())
    team = form_team()
    rows = [("Project title", info["title"]), ("Problem number", task), ("Brief Project Description", info["description"]),
            ("Modality Tags", ", ".join(info["modality_tags"])), ("Keywords", ", ".join(info["keywords"])),
            ("Code Repository Link", info["links"]["repo"]), ("Video Pitch Link", info["links"]["video"]),
            ("Documentation / Write-up Link", info["links"]["paper"]), ("How many members", len(team["members"]))]
    for i, m in enumerate(team["members"], 1):
        rows += [(f"M{i} - {k}", m[f]) for k, f in (("Full Name", "name"), ("Email", "email"), ("Affiliation", "affiliation"),
                                                     ("Role", "role"), ("Participation Site", "site"))]
    for label, value in rows:
        print(f"{label}:\t{value}")
    print("Integrity Agreement and Public Showcase Consent: the owner reviews both and chooses consent.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("new", "check", "form"))
    parser.add_argument("task", help="task ID such as 1.20, or --all with check", nargs="?")
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args(argv)
    if args.command in ("new", "form"):
        board.require(args.task, f"{args.command} needs a task ID")
        (new if args.command == "new" else form)(args.task)
        return 0
    tasks = sorted((p.parent.parent.name for p in ROOT.glob("tasks/*/submission/submission.json")),
                   key=board.number) if args.all else [args.task]
    failed = 0
    for task in tasks:
        found = gaps(task)
        failed += bool(found)
        print(f"{task}: {'READY' if not found else 'NOT READY'}")
        for gap in found:
            print(f"  - {gap}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
