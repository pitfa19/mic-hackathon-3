"""Build the task handovers from local records. No network or experiment imports."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parents[1]
GH = "https://github.com/pitfa19/mic-hackathon-3"
ARCH = "swarm/karla-reports"
TRACKS = ("Data analysis & reconstruction", "Physics discovery", "Active experiment")
TEAM = ("Fabijan", "Frane", "Lovro", "Unassigned")
HOLD = {"1.26", "2.11"}
PARKED = {"3.2", "3.3"}
DEFER = set("1.12 1.16 1.18 1.21 3.1 3.4 3.14 3.15 3.16 3.17".split())
STATUS = {"verified": "Replayed gain", "preliminary": "Preliminary", "negative": "Negative",
          "blocked": "Blocked", "baseline": "Baseline", "held": "Held"}
VERDICT = {"+": "Local gain", "-": "Negative", "?": "Blocked or inconclusive"}
FIELDS = set("id title owner priority effort evidence goal scoring best findings data reproduce next submission sources".split())
INDEX = json.loads((ROOT / "tools/sources.json").read_text())
AUTO = "<!-- Built by tools/board.py. Edit task.json and regenerate. -->"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def activity(t):
    if t in HOLD:
        return "Safety hold"
    if t in PARKED:
        return "Slack parked"
    if t in DEFER:
        return "Deferred"
    return "Reserved" if t == "1.11" else "Paused"


def number(t):
    return tuple(map(int, t.split(".")))


def local(path, label=None):
    target = (ROOT / path).resolve()
    require(target.is_relative_to(ROOT) and target.exists(), f"Missing or unsafe source {path}")
    return f"[{label or path}](../../{quote(path, safe='/.-_')})"


def lines(path):
    return (ROOT / path).read_text(encoding="utf-8").splitlines()


def records():
    brief = lines("_brief/problems.md")
    headings = [(i, m[1]) for i, line in enumerate(brief, 1)
                if (m := re.match(r"^## (\d+\.\d+)\b", line))]
    ids = [f"{n}.{k}" for n, count in enumerate([26, 11, 25], 1) for k in range(1, count + 1)]
    require([t for i, t in headings] == ids, "Organizer IDs changed")
    for path, regex in [("swarm/LEDGER.md", r"^\| \d+ \| \*\*(\d+\.\d+)\*\*"),
                        (ARCH + "/Selection.md", r"^\| (\d+\.\d+) ")]:
        found = [m[1] for l in lines(path) if (m := re.match(regex, l))]
        require(sorted(found, key=number) == ids, f"Check IDs in {path}")
    require({p.parent.name for p in ROOT.glob("tasks/*/task.json")} == set(ids), "Missing or unexpected task ID")
    tasks = {}
    for i, (start, t) in enumerate(headings):
        x = json.loads((ROOT / "tasks" / t / "task.json").read_text())
        require(set(x) == FIELDS and x["id"] == t, f"{t} schema")
        require(x["priority"] in ("P0", "P1", "P2") and x["evidence"] in STATUS, f"{t} status")
        require(x["effort"] in ("low", "medium", "high", "unknown"), f"{t} effort")
        require(x["owner"] in (*TEAM[:3], None), f"{t} unknown owner")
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


def inventory(tasks):
    refs = {t: defaultdict(list) for t in tasks}
    for path, ids in INDEX["families"].items():
        for t in ids.split():
            refs[t]["family"].append(path)
    for folder, t in INDEX["frane_dirs"].items():
        refs[t]["frane"].append("agents-f1/" + folder)
    for folder in INDEX["lovro_dirs"]:
        refs[folder.removeprefix("t")]["lovro"].append(folder)
    for wave, values in sorted(INDEX["reviews"].items()):
        for value in values.split():
            refs[value[:-1]]["review"].append((wave, value[-1]))
    for name in ("results", "methods"):
        for i, line in enumerate(lines(f"swarm/{name}.jsonl"), 1):
            row = json.loads(line)
            targets = [row["task"]] if name == "results" else row["tasks_it_fits"]
            require(targets, f"{name} row {i} missing tasks")
            label = row["method_id"] if name == "results" else row["id"]
            require(re.fullmatch(r"[a-zA-Z0-9._+/=-]{1,60}", label), f"{name} row {i} invalid ID")
            for t in dict.fromkeys(targets):
                refs[t][name].append((i, label))
    for p in sorted((ROOT / ARCH).rglob("*.md")):
        path = str(p.relative_to(ROOT))
        category, *parts = p.relative_to(ROOT / ARCH).parts
        if not parts:
            require(category in ("README.md", "Index.md", "Selection.md"), f"Unmapped {path}")
        elif category in ("lessons", "reviews", "skills", "transfers"):
            require(p.stem in INDEX["reviews"], f"Unmapped wave {path}")
        else:
            m = re.fullmatch(r"(\d+\.\d+)(?:-r?(\d+))?", parts[0] if category == "mini" else p.stem)
            require(m and m[1] in refs, f"Unmapped {path}")
            refs[m[1]]["archive"].append((int(m[2] or 1), category, path))
    for t, x in tasks.items():
        require(refs[t]["family"], f"{t} missing baseline")
        if x["evidence"] == "verified":
            require(any(v == "+" for _, v in refs[t]["review"]), f"{t} missing review")
    return refs


def review_summary(ref):
    reviews = ref["review"]
    if not reviews:
        return "No independent review in this snapshot."
    gains = [w for w, v in reviews if v == "+"]
    latest, v = reviews[-1]
    result = f"Last review [{latest}](../../{ARCH}/reviews/{latest}.md) · {VERDICT[v].lower()}."
    if gains and v != "+":
        result += f" Earlier gain [{gains[-1]}](../../{ARCH}/reviews/{gains[-1]}.md) still stands."
    if gains:
        result += " Credit applies only to the replayed comparison."
    return result


def code_links(ref):
    links = []
    for path in ref["family"]:
        links += [local(path, f"{path} code"), local(path + "/BASELINE.md", "Baseline")]
    links += [local(path, "Frane’s " + path.split("/")[-1]) for path in ref["frane"]]
    for folder in ref["lovro"]:
        links.append(f"[Lovro’s {folder}]({GH}/tree/{INDEX['lovro']}/lovro-overnight/{folder})")
    return " · ".join(links)


def history(x, ref):
    t = x["id"]
    out = [f"# {t} · Evidence and code", "", f"[Task](README.md) · [Board](../../README.md) · [Source guide](../../SOURCES.md)", "",
           x["best"], "", x["findings"], "", review_summary(ref), "", "## Sources for this handover", "",
           code_links(ref), ""]
    out += ["- " + local(p) for p in x["sources"]]
    if t in PARKED:
        out.append("- " + local(f"swarm/dossiers/{t}.md", "Historical access notes"))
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
    for key, title in (("results", "Original result rows"), ("methods", "Candidate methods, including untested ideas")):
        if ref[key]:
            out += ["", f"## {title}", "", " · ".join(f"[{label} · {i}](../../swarm/{key}.jsonl#L{i})" for i, label in ref[key])]
    return out

def task_page(x, ref):
    t = x["id"]
    owner = x["owner"] or "Unassigned"
    out = [f"# {t} · {x['title']}", "",
           f"[All tasks](../../README.md) · [Organizer brief]({x['brief']}) · [Evidence and code](RESULTS.md) · [Handoff](../../TEAM.md)", "",
           f"**{activity(t)}** · {owner} · {x['priority']} · {x['effort']} effort · {STATUS[x['evidence']]}", "",
           x["goal"], "", f"**Local evidence** · {x['best']}", "", x["findings"], "", review_summary(ref), "",
           "## Scoring", "", x["scoring"], "", "## Data and access", "", x["data"], "",
           "## Reproduction", "", x["reproduce"], ""]
    if t not in HOLD:
        out += [code_links(ref), ""]
    out += ["## Next decision" if len(x["next"]) == 1 else "## Next tests after restart", ""]
    out += [f"{i}. {item}" for i, item in enumerate(x["next"], 1)]
    return out + ["", "## Delivery requirements", "", x["submission"], "",
                  "[Open result history](RESULTS.md) · [Edit task record](task.json)"]


def table(rows, prefix="", planning=False):
    if not rows:
        return ["No paused tasks on this list."]
    out = ["| Task | Owner | State | Evidence history | Priority / effort | " +
           ("Next decision" if planning else "Best local evidence or blocker") + " |",
           "|---|---|---|---|---|---|"]
    for x in rows:
        t = x["id"]
        text = x["next"][0] if planning else x["best"]
        out.append(f"| [{t} {x['title']}]({prefix}tasks/{t}/) | {x['owner'] or 'Unassigned'} | {activity(t)} | "
                   f"[{STATUS[x['evidence']]}]({prefix}tasks/{t}/RESULTS.md) | {x['priority']} · {x['effort']} | {text} |")
    return out


def people(tasks):
    for person in TEAM:
        group = [x for x in tasks.values() if (x["owner"] or "Unassigned") == person]
        group.sort(key=lambda x: (activity(x["id"]) != "Paused", x["priority"], number(x["id"])))
        yield person, group


def board(tasks, refs):
    gains = sum(any(v == "+" for _, v in r["review"]) for r in refs.values())
    latest = sum(bool(r["review"]) and r["review"][-1][1] == "+" for r in refs.values())
    compared = sum(any(v != "?" for _, v in r["review"]) for r in refs.values())
    paused = sum(activity(t) == "Paused" for t in tasks)
    out = ["# Graz MIC Hackathon 3", "",
           "[Team split](TEAM.md) · [Open worklist](team/UNASSIGNED.md) · [Source guide](SOURCES.md) · [Original brief](_brief/problems.md)", "",
           f"**{len(tasks)} tasks** · {paused} paused · {len(tasks)-paused} deferred, reserved or held · snapshot of 16 December 2026", "",
           "The automated run and report sync are paused. Old “Work” and “In progress” labels describe the last export. "
           "The 1.7 data download was the sole exception at pause. Its completion is unconfirmed.", "",
           "Open a **task** for its goal, scoring rule, inputs, reproduction steps and next decision. "
           "Open **evidence** for the underlying code, comparisons and independent checks.", "",
           "## Where to start the split", "",
           "- **[3.13 · Reusable skills](tasks/3.13/)**. Frane’s five skills passed 48 of 50 local checks. Compare with Lovro under equal time and seeds. Earlier autofocus stayed faster but lost a pass on extra seeds.",
           "- **[1.20 · Atomic distances](tasks/1.20/)**. The mini reduced pair error from 6.70 to 0.57 pm on shared pairs. One simulated crystal limits the claim. Check different spacings before relying on it.",
           "- **[3.19 · SEM stopping](tasks/3.19/)**. Frane’s rule accepted 10 of 12 regions with no wrong accepts. The rule was chosen after seeing errors. Test the frozen policy on new specimens.",
           "", "Use the [team view](TEAM.md) to divide the work by expertise and effort.",
           "", "## How to read the results", "",
           f"Independent local checks reached a gain or a reproducible negative on **{compared} distinct tasks**. "
           f"**{gains}** had a gain at least once. **{latest}** had a gain in their latest review. "
           "Later negative tests on [2.4](tasks/2.4/RESULTS.md), [2.5](tasks/2.5/RESULTS.md), [2.10](tasks/2.10/RESULTS.md) and [3.21](tasks/3.21/RESULTS.md) leave earlier gains intact.", "",
           "**Replayed gain** applies to a specific local comparison. A newer score in the same row may still be preliminary. "
           "**Preliminary** covers developer results or indirect tests. **Negative** means a tested approach fell short. "
           "**Baseline** means the starting method only. **Blocked** and **held** identify missing prerequisites and restrictions. "
           "No row implies an official submission or permission to run.", "",
           "**P0** is a strong handoff candidate, **P1** a plausible next test and **P2** a lower priority or blocked task. Effort estimates cover the next meaningful step.", "",
           " · ".join(f"[{name}](#track-{n})" for n, name in enumerate(TRACKS, 1))]
    for n, name in enumerate(TRACKS, 1):
        group = [x for t, x in tasks.items() if t.startswith(f"{n}.")]
        out += ["", f'<a id="track-{n}"></a>', "", f"## {n} · {name} ({len(group)})", ""] + table(group)
    return out + ["", "Update one [task record](tasks/1.2/task.json) and run `python3 tools/board.py`. "
                  "See [editing and checks](TEAM.md#editing-and-checks)."]


def team_pages(tasks):
    out = ["# Team split", "", "[All tasks](README.md) · [Code and archives](SOURCES.md)", "",
           "Fabijan, Frane and Lovro will choose the split together. A contribution is evidence of prior work. "
           "Only the owner field records responsibility. Frane retains 1.11.", "",
           "| Worklist | Total | Paused | Reserved, deferred or held | Effort on paused tasks (low / medium / high / unknown) |",
           "|---|---:|---:|---:|---|"]
    pages = {}
    for person, group in people(tasks):
        paused = [x for x in group if activity(x["id"]) == "Paused"]
        other = [x for x in group if activity(x["id"]) != "Paused"]
        counts = Counter(x["effort"] for x in paused)
        effort = " / ".join(str(counts[k]) for k in ("low", "medium", "high", "unknown"))
        path = f"team/{person.upper()}.md"
        out.append(f"| [{person}]({path}) | {len(group)} | {len(paused)} | {len(other)} | {effort} |")
        pages[path] = [f"# {person} · {len(group)} {'task' if len(group) == 1 else 'tasks'}", "", "[Team](../TEAM.md) · [All tasks](../README.md)", "",
                       "## Paused tasks by priority", ""] + table(paused, "../", True)
        if other:
            pages[path] += ["", "## Reserved, deferred or held", ""] + table(other, "../", True)
    pages["TEAM.md"] = out + ["", "## Make the split", "",
        "1. Start with the [open worklist](team/UNASSIGNED.md). Pick a few P0 tasks each by familiarity with the code and data.",
        "2. Balance the remaining tasks by effort and shared setup. Check access before counting blocked work toward a delivery target.",
        "3. Agree on one owner per ID. Leave holds and reservations in place. Changing the owner never reactivates compute or expands access.",
        "4. For each handoff, read the local result and its failure case together. Agree on the first test, metric and condition for stopping.", "",
        "## Editing and checks", "",
        "Edit `tasks/<id>/task.json` in your branch. Set `owner` to `Fabijan`, `Frane`, `Lovro` or `null`. "
        "Update the result, comparison conditions, next steps and tracked sources together. Use a single stop reason or three prioritized actions.", "",
        "```sh", "python3 tools/board.py", "python3 tools/board.py --check", "python3 -m unittest discover -s tools -p 'test_board.py'", "```", "",
        "Use Python 3.10 or later from the repository root. Commit the edited records with the regenerated pages. "
        "When parallel edits overlap, merge the records first and regenerate the shared tables once. "
        "If the source snapshot changes, check the review map in `tools/sources.json` against the new reports first.", "",
        "Keep large inputs, private access links and credentials out of Git. The team split does not authorize science runs, hardware, submissions or paid services."]
    return pages

def sources(tasks, refs):
    out = ["# Source guide", "", "[Board](README.md) · [Team](TEAM.md)", "",
           "Task folders are the entry points. Implementations stay at their working paths so original commands, imports and relative file references survive. "
           "Read the task page before using an old command. Many experiments require separate inputs or simulators.", "",
           "## What the archive contains", "",
           f"- [Main snapshot]({GH}/tree/{INDEX['base']}) · [Brief](_brief/problems.md) · [Early ranking](swarm/LEDGER.md) · [Historical claims](swarm/CLAIMS.md)",
           f"- [Karla export]({ARCH}/README.md) · [Selection]({ARCH}/Selection.md) · [Research journal]({ARCH}/Index.md) · [Reviews]({ARCH}/reviews/)",
           "- [Access notes](swarm/ACCESS.md) · [Previous deferrals](swarm/DEFERRED.md) · [External dependencies](swarm/upstream-repos.txt)",
           "- [Result log](swarm/results.jsonl) · [Method catalog](swarm/methods.jsonl) · [Related competitions](competition-analogues/mapping_combined.md)",
           "- [Original coordination notes](swarm/README.md) · [Team notes](swarm/NOTES.md) · [Frane’s implementations](agents-f1/)",
           f"- [Lovro’s branch snapshot]({GH}/tree/{INDEX['lovro']}/lovro-overnight) · the links below preserve the version used. Branch contents may include work by multiple people.", "",
           "Older boards describe the time of export. Source-specific reports take precedence over progress notes. "
           "A suggested method, an input check and a tested solution are separate records. "
           "The mini’s later 1.20 distance result and 3.22 simulator summary appear in [Selection](swarm/karla-reports/Selection.md). "
           "The earlier 1.20 pilot reports a different metric.", "",
           "## Code families", "", "| Original baseline | Task pages |", "|---|---|"]
    for folder, ids in INDEX["families"].items():
        links = " · ".join(f"[{t}](tasks/{t}/)" for t in ids.split())
        out.append(f"| [{folder}]({folder}/BASELINE.md) | {links} |")
    out += ["", "## Parallel implementations", "", "| Task | Location |", "|---|---|",
            "| [1.5](tasks/1.5/) | [Reconstruction comparison](recon-a/scripts/pl15.py) |",
            "| [1.11](tasks/1.11/) | [Frane’s handoff](bio-seg/bm111/HANDOFF.md) |"]
    for t, ref in refs.items():
        for path in ref["frane"]:
            out.append(f"| [{t}](tasks/{t}/) | [Frane · {path}]({path}/) |")
        for path in ref["lovro"]:
            out.append(f"| [{t}](tasks/{t}/) | [Lovro branch · {path}]({GH}/tree/{INDEX['lovro']}/lovro-overnight/{path}) |")
    return out + ["", "## Coverage", "",
        f"Indexed {len(tasks)} task IDs across all {len(INDEX['families'])} baseline families, "
        f"{len(lines('swarm/results.jsonl'))} result rows, {len(lines('swarm/methods.jsonl'))} method records and "
        f"{len(list((ROOT / ARCH).rglob('*.md')))} archived Markdown files. "
        "Three archive indexes are shared. Each remaining file is linked from the relevant task histories. "
        "The export contains 38 independent reviews. Wave 19 has no report in this snapshot.", "",
        "An index entry verifies that a source is present. It does not certify its contents, reproduce a score, grant access or establish current machine state."]


def build():
    tasks = records()
    refs = inventory(tasks)
    pages = team_pages(tasks)
    pages["README.md"] = board(tasks, refs)
    pages["SOURCES.md"] = sources(tasks, refs)
    for t, x in tasks.items():
        pages[f"tasks/{t}/README.md"] = task_page(x, refs[t])
        pages[f"tasks/{t}/RESULTS.md"] = history(x, refs[t])
    return {path: "\n".join(content + ["", AUTO, ""]) for path, content in pages.items()}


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
    archived = {str(p.relative_to(ROOT)) for p in (ROOT / ARCH).rglob("*.md")}
    require(not archived - linked, f"Unlinked archive entries {sorted(archived-linked)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check all pages without writing")
    args = parser.parse_args()
    pages = build()
    validate(pages)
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
