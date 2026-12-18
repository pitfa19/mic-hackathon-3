"""Build the task handovers from local records. No network or experiment imports."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote, unquote

if __package__:
    from . import prepare
else:
    import prepare

ROOT = Path(__file__).resolve().parents[1]
REPLAYS = json.loads((ROOT / "tools/replays.json").read_text())
FRANE_REPLAYS = json.loads((ROOT / "tools/frane_replays.json").read_text())
GH = "https://github.com/pitfa19/mic-hackathon-3"
ARCH = "archive/swarm/karla-reports"
TRACKS = ("Data analysis & reconstruction", "Physics discovery", "Active experiment")
TEAM = ("Fabijan", "Frane", "Lovro", "Unassigned")
# A manual completion mark records finished local work. Tally confirms delivery.
PROGRESS = {"done": "Reviewed", "working": "In progress"}
COLORS = {"Done": "#16af79", "In progress": "#3286f6", "Reviewed": "#9167df",
          "Open": "#91a4ba", "Waiting": "#e9a23b"}
HOLD = set()
PARKED = {"3.2", "3.3"}
DEFER = set("3.1 3.4 3.14 3.15 3.16 3.17".split())
STATUS = {"verified": "Replayed gain", "preliminary": "Preliminary", "negative": "Negative",
          "blocked": "Blocked", "baseline": "Baseline", "held": "Held"}
VERDICT = {"+": "Local gain", "-": "Negative", "?": "Blocked or inconclusive"}
FIELDS = set("id title owner priority effort evidence goal scoring best findings data reproduce next submission sources".split())
INDEX = json.loads((ROOT / "tools/sources.json").read_text())
AUTO = "<!-- Built by tools/board.py. Edit task.json and regenerate. -->"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def folder_name(task, owner):
    require(re.fullmatch(r"[123]\.\d+", task), f"Invalid ID {task}")
    if task in HOLD:
        require(owner is None, f"{task} must remain held")
        return task
    require(owner in TEAM[:3], f"{task} requires one named owner")
    require(task != "1.11" or owner == "Frane", "Preserve Frane's reservation")
    return task


def folders():
    result = {}
    for p in ROOT.glob("tasks/*/task.json"):
        name = p.parent.name
        task = name
        require(task not in result, f"Duplicate task {task}")
        result[task] = name
    return result


FOLDERS = folders()


def activity(t):
    if t in HOLD:
        return "Safety hold"
    if t in PARKED:
        return "Slack parked"
    if t in DEFER:
        return "Deferred"
    return "Reserved" if t == "1.11" else "Paused"


def is_submitted(task):
    path = ROOT / "tasks" / FOLDERS[task] / "submission" / "submission.json"
    if not path.is_file():
        return False
    entry = json.loads(path.read_text(encoding="utf-8"))
    return (entry.get("problem_number") == task and entry.get("status") == "submitted"
            and bool(entry.get("submitted_at")))


def state(x):
    if is_submitted(x["id"]):
        return "Done"
    return PROGRESS.get(x.get("progress"), activity(x["id"]))


def set_progress(x, value):
    if value == "reset":
        x.pop("progress", None)
        return
    require(value in PROGRESS, "Choose working, done or reset")
    require(activity(x["id"]) in ("Paused", "Reserved"), f"{x['id']} is {activity(x['id'])}")
    x["progress"] = value


def number(t):
    return tuple(map(int, t.split(".")))


def local(path, label=None):
    target = (ROOT / path).resolve()
    require(target.is_relative_to(ROOT) and target.exists(), f"Missing or unsafe source {path}")
    return f"[{label or path}](../../{quote(path, safe='/.-_')})"


def lines(path):
    return (ROOT / path).read_text(encoding="utf-8").splitlines()


def records():
    brief = lines("shared/brief/problems.md")
    headings = [(i, m[1]) for i, line in enumerate(brief, 1)
                if (m := re.match(r"^## (\d+\.\d+)\b", line))]
    ids = [f"{n}.{k}" for n, count in enumerate([26, 11, 25], 1) for k in range(1, count + 1)]
    require([t for i, t in headings] == ids, "Organizer IDs changed")
    for path, regex in [("archive/swarm/LEDGER.md", r"^\| \d+ \| \*\*(\d+\.\d+)\*\*"),
                        (ARCH + "/Selection.md", r"^\| (\d+\.\d+) ")]:
        found = [m[1] for l in lines(path) if (m := re.match(regex, l))]
        require(sorted(found, key=number) == ids, f"Check IDs in {path}")
    require(set(FOLDERS) == set(ids), "Missing or unexpected task ID")
    tasks = {}
    for i, (start, t) in enumerate(headings):
        x = json.loads((ROOT / "tasks" / FOLDERS[t] / "task.json").read_text())
        require(set(x) - {"progress"} == FIELDS and x["id"] == t, f"{t} schema")
        if "progress" in x:
            require(x["progress"] in PROGRESS, f"{t} invalid progress")
            set_progress(x, x["progress"])
        require(x["priority"] in ("P0", "P1", "P2") and x["evidence"] in STATUS, f"{t} status")
        require(x["effort"] in ("low", "medium", "high", "unknown"), f"{t} effort")
        require(FOLDERS[t] == folder_name(t, x["owner"]), f"{t} folder must match its task ID")
        require(t != "1.11" or x["owner"] == "Frane", "Preserve Frane's reservation")
        require(t not in HOLD or (x["owner"] is None and x["evidence"] == "held"), f"{t} safety hold")
        require(isinstance(x["next"], list) and len(x["next"]) in (1, 3), f"{t} next actions")
        require(isinstance(x["sources"], list) and len(x["sources"]) == len(set(x["sources"])) > 0, f"{t} sources")
        for s in [x[k] for k in FIELDS - {"owner", "next", "sources"}] + x["next"] + x["sources"]:
            require(isinstance(s, str) and s.strip() and not re.search(
                r"[\r\n|<>]|\]\(|://|/Users/|/home/|gh[pousr]_|github_pat_|AKIA[A-Z0-9]{16}", s), f"{t} unsafe field")
        end = headings[i+1][0] - 1 if i+1 < len(headings) else len(brief)
        while end > start and (brief[end-1].startswith("# ") or not brief[end-1].strip()):
            end -= 1
        x["brief"] = f"{GH}/blob/{INDEX['base']}/_brief/problems.md#L{start}-L{end}"
        tasks[t] = x
    return tasks


def archive_files():
    return [*(ROOT / ARCH).rglob("*.md"), *ROOT.glob("tasks/*/research/*/**/*.md")]


def inventory(tasks):
    refs = {t: defaultdict(list) for t in tasks}
    for path, ids in INDEX["families"].items():
        for t in ids.split():
            refs[t]["family"].append(path)
    for t in INDEX["frane_dirs"].values():
        refs[t]["frane"].append(f"tasks/{FOLDERS[t]}/solutions/frane")
    for folder in INDEX["lovro_dirs"]:
        refs[folder.removeprefix("t")]["lovro"].append(folder)
    for wave, values in sorted(INDEX["reviews"].items()):
        for value in values.split():
            refs[value[:-1]]["review"].append((wave, value[-1]))
    for name in ("results", "methods"):
        for i, line in enumerate(lines(f"archive/swarm/{name}.jsonl"), 1):
            row = json.loads(line)
            targets = [row["task"]] if name == "results" else row["tasks_it_fits"]
            require(targets, f"{name} row {i} missing tasks")
            label = row["method_id"] if name == "results" else row["id"]
            require(re.fullmatch(r"[a-zA-Z0-9._+/=-]{1,60}", label), f"{name} row {i} invalid ID")
            for t in dict.fromkeys(targets):
                refs[t][name].append((i, label))
    for p in sorted(archive_files()):
        path = str(p.relative_to(ROOT))
        rel = p.relative_to(ROOT)
        if rel.parts[0] == "tasks":
            _, directory, _, category, *parts = rel.parts
            task = directory
        else:
            task = None
            category, *parts = p.relative_to(ROOT / ARCH).parts
        if not parts:
            require(category in ("README.md", "Index.md", "Selection.md"), f"Unmapped {path}")
        elif category in ("lessons", "reviews", "skills", "transfers"):
            require(p.stem in INDEX["reviews"], f"Unmapped wave {path}")
        else:
            m = re.fullmatch(r"(\d+\.\d+)(?:-r?(\d+))?", parts[0] if category == "mini" else p.stem)
            require(m and m[1] == task and task in refs, f"Unmapped {path}")
            refs[m[1]]["archive"].append((int(m[2] or 1), category, path))
    for t, x in tasks.items():
        require(refs[t]["family"], f"{t} missing baseline")
        if x["evidence"] == "verified":
            require(any(v == "+" for _, v in refs[t]["review"]), f"{t} missing review")
    return refs


def review_summary(ref, x):
    reviews = ref["review"]
    if not reviews:
        if x["id"] == "1.20":
            path = f"tasks/{FOLDERS['1.20']}/solutions/metrology/evidence/audit/summary.csv"
            return local(path, "Independent synthetic review") + " · Separate from the archived review counts."
        return "No independent review in this snapshot."
    gains = [w for w, v in reviews if v == "+"]
    latest, v = reviews[-1]
    restart = f"tasks/{FOLDERS[x['id']]}/RESTART.md"
    label = "Last review"
    if restart in x["sources"]:
        label = local(restart, "Current restart brief") + " · Pre-restart review"
    result = f"{label} [{latest}](../../{ARCH}/reviews/{latest}.md) · {VERDICT[v].lower()}."
    if gains and v != "+":
        result += f" Earlier gain [{gains[-1]}](../../{ARCH}/reviews/{gains[-1]}.md) still stands."
    if gains:
        result += " Credit applies only to the replayed comparison."
    return result


def code_links(t, ref):
    links = []
    for key in ("baseline", "solutions", "results", "data", "research"):
        path = f"tasks/{FOLDERS[t]}/{key}"
        if (ROOT / path).is_dir() and any((ROOT / path).rglob("*.*")):
            links.append(local(path, key.title()))
    for person in ("frane", "lovro"):
        if ref[person] or (person == "frane" and t == "1.11"):
            links.append(local(f"tasks/{FOLDERS[t]}/solutions/{person}", person.title()))
    if t in prepare.HOLD:
        return " · ".join(links + [local("archive/held/gyms-data/RESULTS-211-126.md", "Archived comparison")])
    for family in ref["family"]:
        links.append(local(f"shared/{family}/BASELINE.md", f"{family} notes"))
    if t in ("3.15", "3.16", "3.17"):
        links.append(local("shared/nanosurf/t315_317_smoke.py", "Shared baseline"))
    if t in ("1.6", "1.7"):
        links.append(local("shared/registration/scripts/rfi_match.py", "Shared registration"))
    return " · ".join(links)


def history(x, ref):
    t = x["id"]
    out = [f"# {t} · Evidence and code", "", f"[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)", "",
           x["best"], "", x["findings"], "", review_summary(ref, x), "", "## Sources for this handover", "",
           *([code_links(t, ref), ""] if t not in HOLD else [])]
    out += ["- " + local(p) for p in x["sources"]]
    if t in PARKED:
        out.append("- " + local(f"tasks/{FOLDERS[t]}/research/dossier.md", "Historical access notes"))
    if ref["review"]:
        out += ["", "## Independent checks", "", "| Wave | Local outcome | Supporting records |", "|---|---|---|"]
        for wave, verdict in ref["review"]:
            children = " · ".join(local(f"{ARCH}/{k}/{wave}.md", k.title()) for k in ("lessons", "transfers", "skills"))
            out.append(f"| {wave} | {local(f'{ARCH}/reviews/{wave}.md', VERDICT[verdict])} | {children} |")
    if ref["archive"]:
        out += ["", "## Research history", "", "A plan records intent. Only a report can support a result. Recovery notes and mini runs are listed separately.",
                "", "| Version | Report | Supporting records |", "|---|---|---|"]
        groups = defaultdict(dict)
        for n, kind, path in sorted(ref["archive"]):
            if kind not in ("mini", "recovery"):
                groups[n][kind] = path
        for n, files in sorted(groups.items(), reverse=True):
            result = local(files.pop("experiments"), "Experiment") if "experiments" in files else "No report"
            out.append(f"| {n} | {result} | " + " · ".join(local(p, k.title()) for k, p in files.items()) + " |")
        for n, kind, path in ref["archive"]:
            if kind in ("mini", "recovery"):
                out.extend(["", local(path, f"{kind.title()} · {Path(path).name}")])
    if t in HOLD or t in prepare.HOLD:
        return out
    for key, title in (("results", "Original result rows"), ("methods", "Candidate methods, including untested ideas")):
        if ref[key]:
            out += ["", f"## {title}", "", " · ".join(f"[{label} · {i}](../../archive/swarm/{key}.jsonl#L{i})" for i, label in ref[key])]
    return out

def task_page(x, ref):
    t = x["id"]
    owner = x["owner"] or "Unassigned"
    navigation = f"[All tasks](../README.md) · [Organizer brief]({x['brief']}) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)"
    if f"tasks/{FOLDERS[t]}/RESTART.md" in x["sources"]:
        navigation += " · [Worker brief](RESTART.md)"
    out = [f"# {t} · {x['title']}", "",
           navigation, "",
           f"**{state(x)}** · [{owner}](../../team/{owner.upper()}.md) · {x['priority']} · {x['effort']} effort · {STATUS[x['evidence']]}", "",
           x["goal"], "", *([code_links(t, ref), ""] if t not in HOLD else []), f"**Local evidence** · {x['best']}", "", x["findings"], "", review_summary(ref, x), "",
           "## Scoring", "", x["scoring"], "", "## Data and access", "", x["data"], "",
           "## Reproduction", "", f"[Checkout requirements](../../REPRODUCIBILITY.md#task-{t.replace('.', '-')}) · [Submission checklist](../../SUBMISSION.md)", ""]
    if t in REPLAYS:
        target = "reproduction/" if "records" in REPLAYS[t] else "results/score-check/"
        out += [f"From the repository root run `python3 -B tools/reproduce.py {t} --details`. "
                f"[Replay files and scope]({target})", "", "**Original run notes**", ""]
    out += [x["reproduce"], ""]
    if t not in HOLD and t not in prepare.HOLD:
        out += ["Older commands use the original folder layout. [Prepare a local copy](../../SOURCES.md#reproduction) "
                f"with `python3 tools/prepare.py {t} /absolute/new/folder`. External inputs are separate.", ""]
    out += ["## Next decision" if len(x["next"]) == 1 else "## Next tests after restart", ""]
    out += [f"{i}. {item}" for i, item in enumerate(x["next"], 1)]
    return out + ["", "## Delivery requirements", "", x["submission"], "",
                  "[Open result history](RESULTS.md) · [Edit task record](task.json)"]


def table(rows, prefix="", planning=False):
    if not rows:
        return ["No tasks in this group."]
    out = ["| Task | Owner | State | Evidence history | Priority / effort | " +
           ("Next decision" if planning else "Best local evidence or blocker") + " |",
           "|---|---|---|---|---|---|"]
    for x in rows:
        t = x["id"]
        text = x["next"][0] if planning else x["best"]
        out.append(f"| [{t} {x['title']}]({prefix}tasks/{FOLDERS[t]}/) | {x['owner'] or 'Unassigned'} | {state(x)} | "
                   f"[{STATUS[x['evidence']]}]({prefix}tasks/{FOLDERS[t]}/RESULTS.md) | {x['priority']} · {x['effort']} | {text} |")
    return out


def people(tasks):
    for person in TEAM:
        group = [x for x in tasks.values() if (x["owner"] or "Unassigned") == person]
        group.sort(key=lambda x: (activity(x["id"]) != "Paused", x["priority"], number(x["id"])))
        yield person, group


def progress_rows(tasks, refs):
    rows = {name: Counter() for name in TEAM[:3]}
    for t, x in tasks.items():
        if not x["owner"]:
            continue
        current = state(x)
        if current in COLORS:
            label = current
        elif activity(t) != "Paused" or x["evidence"] in ("held", "blocked"):
            label = "Waiting"
        elif any(v in ("+", "-") for _, v in refs[t]["review"]):
            label = "Reviewed"
        else:
            label = "Open"
        rows[x["owner"]][label] += 1
    return {"Team": sum(rows.values(), Counter()), **rows}


def progress_svg(rows):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="816" height="202" viewBox="0 0 816 202" role="img">',
           '<title>Team progress by owner</title>',
           '<style>text{font:15px system-ui,sans-serif;fill:#283444;font-variant-numeric:tabular-nums}'
           '.strong{font-weight:700}.small{font-size:13px;fill:#59677a}.bg{fill:#fff}'
           '@media(prefers-color-scheme:dark){text{fill:#e6edf3}.small{fill:#b0bdcd}.bg{fill:#0d1117}}</style>',
           '<rect class="bg" width="816" height="202" rx="8"/>']
    for i, (label, color) in enumerate(COLORS.items()):
        x = 440 + 81*i
        svg += [f'<rect x="{x-13}" y="7" width="26" height="4" rx="2" fill="{color}"/>',
                f'<text x="{x}" y="29" text-anchor="middle" class="small">{label}</text>']
    svg.append('<text x="8" y="29" class="small">Owner</text><text x="110" y="29" class="small">Assigned tasks</text>')
    for i, (owner, counts) in enumerate(rows.items()):
        y = 55 + i*41
        svg.append(f'<g class="row"><text x="8" y="{y+5}" class="strong">{owner}</text>')
        n = sum(counts.values())
        step = 294 / max(n, 1)
        k = 0
        for j, (label, color) in enumerate(COLORS.items()):
            for _ in range(counts[label]):
                svg.append(f'<rect x="{110+k*step:.2f}" y="{y-8}" width="{step*.84:.2f}" height="16" rx="{min(step*.2, 3):.2f}" fill="{color}"/>')
                k += 1
            svg.append(f'<text x="{440+j*81}" y="{y+5}" text-anchor="middle" class="{"strong" if i == 0 else ""}">{counts[label]}</text>')
        svg.append('</g>')
    return "\n".join(svg + ['</svg>', ''])


def dashboard(tasks, rows):
    alt = ". ".join(name + " " + ", ".join(f"{counts[k]} {k.lower()}" for k in COLORS)
                    for name, counts in rows.items())
    out = [f"![{alt}](team/progress.svg)", ""]
    for label in ("In progress", "Done"):
        groups = []
        for owner, group in people(tasks):
            links = [f"[{x['id']}](tasks/{FOLDERS[x['id']]}/)" for x in group if state(x) == label]
            if links:
                groups.append(owner + " " + ", ".join(links))
        if groups:
            out += [f"**{label}** · " + " · ".join(groups), ""]
    out += [f"**{sum(rows['Team'].values())} assigned** · [{len(HOLD)} unassigned](team/UNASSIGNED.md) · "
            "[Update progress](TEAM.md#update-progress)", "",
            "Each segment is one task. Done means Tally receipt recorded. Reviewed includes completed local work. "
            "Waiting includes blockers, deferrals and reservations.", ""]
    return out


def confirmed_submissions(tasks):
    links = []
    for task in sorted(tasks, key=number):
        folder = FOLDERS[task]
        if is_submitted(task):
            links.append(f"[{task}](tasks/{folder}/submission/submission.json)")
    if not links:
        return []
    return ["**Tally submissions confirmed · Do not resubmit** · " + " · ".join(links),
            "", "[Submission log and dates](SUBMISSION.md#confirmed-submissions)", ""]


def board(tasks, rows):
    out = ["# Machine Learning for Microscopy · Graz 2026", "",
           f"Our team worked on {len(tasks)} challenges at the third Machine Learning for Microscopy Hackathon. "
           "We reconstruct and measure microscope images, test physical models and build agents that operate virtual instruments.", "",
           "[All tasks](tasks/) · [Reproduction audit](REPRODUCIBILITY.md) · [Submission guide](SUBMISSION.md) · [Team](TEAM.md)", "",
           "## Find a project", ""]
    for n, name in enumerate(TRACKS, 1):
        ids = [t for t in tasks if t.startswith(f"{n}.")]
        out.append(f"- [{name}](tasks/README.md#track-{n}) · {ids[0]} to {ids[-1]}")
    return out + ["", "Each numbered folder contains the task brief, scoring rule, data requirements and reproduction notes. "
                  "Its `RESULTS.md` links the evidence. Start with [aspirin diffraction](tasks/1.1/), "
                  "[graphene spectra](tasks/2.3/) or [virtual microscope control](tasks/3.22/).", "",
                  "[Fabijan](team/FABIJAN.md) · [Frane](team/FRANE.md) · [Lovro](team/LOVRO.md)", "",
                  dashboard(tasks, rows)[0], "",
                  "**Done** means Tally confirmed receipt and the team logged it here. "
                  "Reviewed includes completed work with no receipt logged here. The organizers decide eligibility for late entries.", "", *confirmed_submissions(tasks),
                  "## Reproduce a result", "",
                  "Use Python 3.10 or later at the repository root. The first command shows five comparisons. "
                  f"The second checks all 22 of Fabijan’s recorded results and Frane’s {len(FRANE_REPLAYS)} packaged replays offline, "
                  "with a separate summary for each. `--frane` runs only Frane’s packs. The third replays Lovro’s focus and corrector scores.", "",
                  "```sh", "python3 -B tools/reproduce.py 1.1 1.8 1.2 2.3 3.22 --details",
                  "python3 -B tools/reproduce.py --all", "python3 -B tasks/3.8/research/replay-1217/check.py", "```", "",
                  "Check the [task-by-task audit](REPRODUCIBILITY.md) before attempting a full run. "
                  "Some experiments need separate data, weights, simulator versions or run packages. "
                  "The [source guide](SOURCES.md) explains older paths and the archive.", "",
                  "## Submit a challenge", "",
                  "Send one entry per team per challenge by **18 December 2026, 05:59 Zagreb time**. "
                  "Include the exact code revision with a README, a one- or two-page PDF and a roughly two-minute video. "
                  "Google Drive is allowed. Share the individual video file with anyone who has the link as a viewer. "
                  "Test all three links signed out.", "",
                  "Open the [form and submission checklist](SUBMISSION.md) for the fields, extra portals and task-specific files. "
                  "Keep the confirmation ID for each entry.", "",
                  "[Organizer briefs](shared/brief/problems.md) · [Shared baselines](shared/) · [Editing and checks](TEAM.md#editing-and-checks)"]


def directory(tasks):
    out = ["# Task directory", "", "[Home](../README.md) · [Team](../TEAM.md) · [Reproduction audit](../REPRODUCIBILITY.md)", "",
           "Open a task for its instructions or the evidence link for its results. "
           "Replayed gain refers to a particular archived comparison. A newer result may still be preliminary. "
           "P0 to P2 indicate internal priorities, highest first."]
    for n, name in enumerate(TRACKS, 1):
        group = [x for t, x in tasks.items() if t.startswith(f"{n}.")]
        out += ["", f'<a id="track-{n}"></a>', "", f"## {n} · {name} ({len(group)})", ""] + table(group, "../")
    return out


def team_pages(tasks):
    out = ["# Team split", "", "[All tasks](README.md) · [Code and archives](SOURCES.md)", "",
           "The initial split assigned 20 tasks per person. "
           "Frane retains his reservation on 1.11.", "",
           "| Worklist | Total | In scope | In scope without a recorded blocker | P0 | Deferred, reserved or held | Effort in scope (low / medium / high / unknown) |",
           "|---|---:|---:|---:|---:|---:|---|"]
    pages = {}
    for person, group in people(tasks):
        paused = [x for x in group if state(x) in ("Paused", "In progress", "Reviewed", "Done")]
        other = [x for x in group if x not in paused]
        counts = Counter(x["effort"] for x in paused)
        effort = " / ".join(str(counts[k]) for k in ("low", "medium", "high", "unknown"))
        path = f"team/{person.upper()}.md"
        clear = sum(x["evidence"] not in ("blocked", "held") for x in paused)
        top = sum(x["priority"] == "P0" for x in paused)
        out.append(f"| [{person}]({path}) | {len(group)} | {len(paused)} | {clear} | {top} | {len(other)} | {effort} |")
        navigation = "[Team](../TEAM.md) · [All tasks](../README.md)"
        if person == "Fabijan":
            navigation += " · [11 Karla and Slavica briefs](../shared/FABIJAN_PREPARED_2026-12-17.md)"
        pages[path] = [f"# {person} · {len(group)} {'task' if len(group) == 1 else 'tasks'}", "", navigation, "",
                       "## Tasks by priority", ""] + table(paused, "../", True)
        if other:
            pages[path] += ["", "## Reserved, deferred or held", ""] + table(other, "../", True)
    pages["TEAM.md"] = out + ["", "## How the initial split works", "",
        "The initial split gave each person 13 paused tasks without a recorded blocker. "
        "Check access, availability and evaluation limits before starting any experiment.", "",
        "- **Fabijan** · Reconstruction, registration and image analysis. Start with [1.20](tasks/1.20/), [1.8](tasks/1.8/) and [1.2](tasks/1.2/).",
        "- **Frane** · Existing factory, GUI, stopping policy and heat work, plus force curves. Start with [3.13](tasks/3.13/), [3.19](tasks/3.19/) and [1.14](tasks/1.14/).",
        "- **Lovro** · Simulator policies, TEM physics and geometry. Start with [3.24](tasks/3.24/), [3.21](tasks/3.21/) and [3.8](tasks/3.8/).",
        "", "For [3.13](tasks/3.13/), Frane leads the comparison and both contributors’ solutions are retained. "
        "Deferred tasks stay with their listed owner for tracking. Slack access for 3.2 and 3.3 stays parked. "
        "Fabijan owns the archived score checks for [1.26](tasks/1.26/) and [2.11](tasks/2.11/).", "",
        "## Update progress", "",
        "Run one command from the repo root with your task ID. These examples show the three options for 1.20.", "",
        "```sh", "python3 tools/board.py --set 1.20 working", "python3 tools/board.py --set 1.20 done",
        "python3 tools/board.py --set 1.20 reset", "```", "",
        "The board shows **Done** when `submission/submission.json` records the matching problem number, "
        "`status` of `submitted` and a confirmation time in `submitted_at`. Keep receipt IDs private. "
        "This takes precedence over earlier work marks and preserves the evidence history.", "",
        "Use **working** when you start. The **done** command marks local work complete and shows as **Reviewed** until the team logs a Tally receipt. "
        "Use **reset** to clear your mark. Without a mark, blocked, deferred, parked and reserved tasks show as waiting. "
        "An independent positive or negative result counts as reviewed. Remaining tasks are open.", "",
        "Commit the task record and regenerated files together, including `team/progress.svg`. "
        "The shared dashboard reflects changes merged into main. Status edits never start jobs, change evidence or submit results.", "",
        "## Editing and checks", "",
        "Edit `tasks/<id>/task.json` in your branch. Set `owner` to `Fabijan`, `Frane` or `Lovro`. Changing an owner keeps the task path stable. Rebuild the board after editing the record. "
        "Update the result, comparison conditions, next steps and tracked sources together. Use a single stop reason or three prioritized actions.", "",
        "```sh", "python3 tools/board.py", "python3 tools/board.py --check", "python3 -m unittest discover -s tools", "```", "",
        "Use Python 3.10 or later from the repository root. Commit the edited records with the regenerated pages. "
        "When parallel edits overlap, merge the records first and regenerate the shared tables once. "
        "If the source snapshot changes, check the review map in `tools/sources.json` against the new reports first.", "",
        "Keep large inputs, private access links and credentials out of Git. The team split does not authorize science runs, hardware, submissions or paid services."]
    return pages

def sources(tasks, refs):
    out = ["# Source guide", "", "[Board](README.md) · [Team](TEAM.md)", "",
           "Each task lives in [tasks](tasks/). Open [3.13](tasks/3.13/) to compare two contributions in the same workspace. "
           "Use `baseline/` for reference methods, `solutions/` for implementations, `data/` for tracked inputs and access notes, "
           "`results/` for measurements and `research/` for reports. Only populated directories appear. "
           "A solution may keep fixtures and outputs alongside its code to preserve relative imports.", "",
           "## Reproduction", "",
           "Read the task page and its baseline first. For older commands that expect the original paths, run this from the checkout "
           "with Python 3.10+ and an unused absolute destination outside the repository.", "",
           "```sh", "python3 tools/prepare.py 3.13 /absolute/new/folder", "```", "",
           "This copies the current task files and shared helpers into a separate working directory without running any experiment. "
           "For example, the copied Frane implementation uses `agents-f1/factory313/`. "
           "Edit the canonical sources under `tasks/` and prepare a fresh directory after changes. "
           "See [path map](tools/paths.json) for each original location. "
           "External checkouts, omitted datasets, environments, absolute machine paths and services still need separate setup. "
           "Historical command text records the old environment. The compatibility copy is for the original migrated files. New code should use task-local, configurable paths. Keep large files outside Git. No restart, external access or submission is authorized by these notes.", "",
           "## Coverage limits", "",
           "58 tasks have their own tracked Python, shell or notebook files, including two table checks. Tasks 3.15 to 3.17 share "
           "[one baseline](shared/nanosurf/t315_317_smoke.py). [2.5](tasks/2.5/) has reports and a data description, "
           "but the original scorer and implementation are absent. The legacy copy tool excludes 1.26 and 2.11. Their score checks use archived summaries. "
           "Some original references point to missing diagrams, notebooks, notices and external specifications. "
           "These are marked in the relevant notes.", "",
           "## What the archive contains", "",
           f"- [Main snapshot]({GH}/tree/{INDEX['base']}) · [Brief](shared/brief/problems.md) · [Early ranking](archive/swarm/LEDGER.md) · [Historical claims](archive/swarm/CLAIMS.md)",
           f"- [Karla export]({ARCH}/README.md) · [Selection]({ARCH}/Selection.md) · [Research journal]({ARCH}/Index.md) · [Reviews]({ARCH}/reviews/)",
           "- [Access notes](archive/swarm/ACCESS.md) · [Previous deferrals](archive/swarm/DEFERRED.md) · [External dependencies](archive/swarm/upstream-repos.txt)",
           "- [Result log](archive/swarm/results.jsonl) · [Method catalog](archive/swarm/methods.jsonl) · [Related competitions](shared/competition-analogues/mapping_combined.md)",
           "- [Original coordination notes](archive/swarm/README.md) · [Team notes](archive/swarm/NOTES.md) · [Frane’s implementations](shared/agents-f1/)",
           f"- [Lovro’s branch snapshot]({GH}/tree/{INDEX['lovro']}/lovro-overnight) · copied from this version with original commit history. Branch contents may include work by multiple people.", "",
           "Older boards describe the time of export. Source-specific reports take precedence over progress notes. "
           "A suggested method, an input check and a tested solution are separate records. "
           "The mini’s later 1.20 distance result and 3.22 simulator summary appear in [Selection](archive/swarm/karla-reports/Selection.md). "
           "The earlier 1.20 pilot reports a different metric.", "",
           "## Code families", "", "| Original baseline | Task pages |", "|---|---|"]
    for folder, ids in INDEX["families"].items():
        links = " · ".join(f"[{t}](tasks/{FOLDERS[t]}/)" for t in ids.split())
        out.append(f"| [{folder}](shared/{folder}/BASELINE.md) | {links} |")
    out += ["", "## Parallel implementations", "", "| Task | Location |", "|---|---|",
            "| [1.5](tasks/1.5/) | [Reconstruction comparison](tasks/1.5/solutions/scripts/pl15.py) |",
            "| [1.11](tasks/1.11/) | [Frane’s handoff](tasks/1.11/solutions/frane/HANDOFF.md) |"]
    for t, ref in refs.items():
        for path in ref["frane"]:
            out.append(f"| [{t}](tasks/{FOLDERS[t]}/) | [Frane · {path}]({path}/) |")
        for path in ref["lovro"]:
            out.append(f"| [{t}](tasks/{FOLDERS[t]}/) | [Lovro branch · {path}](tasks/{FOLDERS[t]}/solutions/lovro/) |")
    return out + ["", "## Coverage", "",
        f"Indexed {len(tasks)} task IDs across all {len(INDEX['families'])} baseline families, "
        f"{len(lines('archive/swarm/results.jsonl'))} result rows, {len(lines('archive/swarm/methods.jsonl'))} method records and "
        f"{len(archive_files())} archived Markdown files. "
        "Three archive indexes are shared. Each remaining file is linked from the relevant task histories. "
        "The export contains 38 independent reviews. Wave 19 has no report in this snapshot.", "",
        "An index entry verifies that a source is present. It does not certify its contents, reproduce a score, grant access or establish current machine state."]


def build(tasks=None):
    if tasks is None:
        tasks = records()
    refs = inventory(tasks)
    pages = team_pages(tasks)
    rows = progress_rows(tasks, refs)
    pages["README.md"] = board(tasks, rows)
    pages["tasks/README.md"] = directory(tasks)
    pages["shared/README.md"] = ["# Shared materials", "", "[Source guide](../SOURCES.md) · [Organizer briefs](brief/problems.md) · [Comparable challenges](competition-analogues/mapping_combined.md)", "",
        "These folders contain family baselines, original setup notes and helpers used across tasks. Find each implementation in [tasks](../tasks/).", ""] + [
        f"- [{family}]({family}/) · {ids.replace(' ', ', ')}" for family, ids in INDEX["families"].items()]
    pages["archive/README.md"] = ["# Historical records", "", "[Current board](../README.md) · [Original coordination](swarm/README.md) · [Review records](swarm/karla-reports/reviews/) · [Lovro’s notes](lovro/README.md)", "",
        "Automation is paused. Archived scripts and checklists assume the pre-migration layout. Keep them inactive. "
        "The former publisher targets the old report tree and requires a path update before reuse. "
        "Historical claims and status labels are superseded by the [team split](../TEAM.md)."]
    pages["SOURCES.md"] = sources(tasks, refs)
    for t, x in tasks.items():
        pages[f"tasks/{FOLDERS[t]}/README.md"] = task_page(x, refs[t])
        pages[f"tasks/{FOLDERS[t]}/RESULTS.md"] = history(x, refs[t])
    rendered = {path: "\n".join(content + ["", AUTO, ""]) for path, content in pages.items()}
    rendered["team/progress.svg"] = progress_svg(rows)
    return rendered


def validate(pages):
    linked = set()
    for path, content in pages.items():
        for link in re.findall(r"\]\(([^)]+)\)", content):
            if link.startswith(GH + "/"):
                require(any(f"/{INDEX[key]}/" in (link + "/") for key in ("base", "lovro")), f"Unpinned {link}")
                continue
            target = unquote(link.partition("#")[0])
            dest = ((ROOT / path).parent / target).resolve()
            require(dest.is_relative_to(ROOT), f"Unsafe {link}")
            name = dest.relative_to(ROOT).as_posix()
            require(not target or dest.exists() or name in pages, f"{path} missing {link}")
            linked.add(name)
    archived = {str(p.relative_to(ROOT)) for p in archive_files()}
    require(not archived - linked, f"Unlinked archive entries {sorted(archived-linked)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Check all pages without writing")
    mode.add_argument("--set", nargs=2, metavar=("ID", "STATUS"), help="Mark a task working, done or reset")
    args = parser.parse_args()
    tasks = records()
    if args.set:
        task, value = args.set
        if task not in tasks:
            parser.error(f"Unknown task {task}")
        try:
            set_progress(tasks[task], value)
        except ValueError as exc:
            parser.error(str(exc))
    pages = build(tasks)
    validate(pages)
    if args.set:
        record = {k: v for k, v in tasks[task].items() if k != "brief"}
        pages[f"tasks/{FOLDERS[task]}/task.json"] = json.dumps(record, indent=2, ensure_ascii=False) + "\n"
    changed = []
    for path, content in pages.items():
        p = ROOT / path
        require(not p.is_symlink() and p.resolve().is_relative_to(ROOT), f"Unsafe output {path}")
        if not p.exists() or p.read_text() != content:
            changed.append(path)
            if not args.check:
                p.parent.mkdir(exist_ok=True)
                p.write_text(content, encoding="utf-8")
    if changed and args.check:
        sys.exit("Stale pages: " + ", ".join(changed))
    print(f"62 tasks, {len(pages)} pages, {len(changed)} updated. All archive records linked.")


if __name__ == "__main__":
    main()
