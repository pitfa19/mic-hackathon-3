#!/usr/bin/env python3
"""Offline MIC3 Tally handoff. No browser, uploads, posting or Git writes."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import parse_qs, unquote, urlsplit

TAGS = ("SEM/TEM/STEM", "SPM/AFM", "Digital Twin", "AI agents", "Valency MCP",
        "Claude API credits", "Student team", "Other")
DECISIONS = ("no_prior_entry", "challenge_requirements_checked", "rights_and_credits",
             "pre_event_work_disclosed", "team_primary_authors", "roster_confirmed",
             "owner_text_and_voice", "integrity_reviewed", "showcase_agreed")
REVIEWS = ("code_and_readme_signed_out", "video_played_signed_out",
           "paper_read_signed_out", "results_match_release", "required_inputs_accessible")
ID = re.compile(r"(?:[123]\.[1-9][0-9]*|0\.00)")
SHA = re.compile(r"[0-9a-f]{40}")
PLACEHOLDER = re.compile(r"\b(?:todo|tbd|placeholder|fixme)\b|@@|\\owner\{", re.I)
FIELDS = ("repo", "video", "paper")
PREVIEW_LIST = Path(__file__).resolve().parents[1] / "references" / "videos.md"


def read(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError("Expected a JSON object")
    return value


def private_path(p, repo):
    """Reject symlinks and locations in a Git working tree."""
    if p.is_symlink():
        raise ValueError("Use a regular file outside Git")
    path = p.resolve()
    repo = repo.resolve()
    if repo == path or repo in path.parents or any((d / ".git").exists() for d in path.parents):
        raise ValueError("Keep the packet outside Git")
    return path


def save(path, data, replace=False):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if not replace:
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
        return
    with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as f:
        f.write(text)
    os.replace(f.name, path)


def resolve_task(repo, task):
    if not isinstance(task, str) or not ID.fullmatch(task):
        raise ValueError("Use an exact task string such as 2.10 or 3.12")
    if task == "0.00":
        return None, {}
    choices = [repo / "tasks" / task / "task.json"]
    choices.extend((repo / "tasks").glob(task + "-*/task.json"))
    matches = [p for p in choices if p.is_file()]
    if len(matches) != 1:
        raise ValueError("Missing or ambiguous task record in the selected repo")
    record = read(matches[0])
    if str(record.get("id")) != task:
        raise ValueError("Task number differs from its board record")
    return matches[0].parent, record


def scaffold(repo, task):
    folder, record = resolve_task(repo, task)
    path = folder / "submission" / "submission.json" if folder else None
    d = read(path) if path and path.is_file() else {}
    if d and d.get("problem_number") != task:
        raise ValueError("Manifest challenge ID mismatch or lossy numeric ID")
    if d.get("status") == "submitted":
        raise ValueError("A submitted manifest already exists. Verify its receipt.")
    # Never preload eligibility, credits, permissions or personal details.
    tags = [x for x in d.get("modality_tags", []) if x in TAGS[:4]]
    return {
        "problem_number": task, "title": d.get("title") or record.get("title", ""),
        "description": d.get("description", ""), "modality_tags": tags,
        "other_detail": "", "keywords": d.get("keywords", []),
        "links": {k: d.get("links", {}).get(k, "") for k in FIELDS},
        "alternate_delivery_note": "", "separate_release_note": "",
        "results_commit": d.get("results_commit", ""),
        "results_source_note": "", "team_size": None, "pages": None, "video_seconds": None,
        "declared": {x: False for x in DECISIONS}, "verified": {x: False for x in REVIEWS},
        "receipt": "", "review_digest": ""
    }


def digest(data):
    body = {k: v for k, v in data.items() if k != "review_digest"}
    return hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def filled(value):
    return isinstance(value, str) and value.strip() and not PLACEHOLDER.search(value)


def parse_link(value):
    if not filled(value) or re.search(r"[\s\\<>]", value):
        return None
    try:
        p = urlsplit(value)
        host = p.hostname or ""
        if (p.scheme != "https" or not host or "." not in host or p.username is not None
                or p.port not in (443, None) or host.endswith((".local", ".invalid", ".example", ".test"))
                or host in ("example.com", "example.org", "example.net", "localhost")
                or re.fullmatch(r"[0-9.]+", host) or ":" in host):
            return None
    except ValueError:
        return None
    path = unquote(p.path)
    if (re.search(r"(?i)(?:^|/)(?:folders?|playlists?|studio|drafts?|preview|review|scratch)(?:/|$)", path)
            or (host != "docs.google.com" and re.search(r"/edit(?:/|$)", path))
            or re.search(r"(?i)draft|excerpt|synthetic[-_ ]voice|\.\./", path)
            or re.search(r"(?i)(?:^|&)(?:access_token|token|key|auth|signature|x-amz-\w+)=", unquote(p.query))
            or host in ("studio.youtube.com", "tally.so", "forms.gle")
            or not re.fullmatch(r"[a-z0-9.-]+", host, re.ASCII) or path in ("", "/")):
        return None
    return p


def link_identity(p):
    host = p.hostname.lower()
    if host in ("drive.google.com", "docs.google.com"):
        match = re.search(r"/d/([\w-]+)", unquote(p.path))
        if match:
            return ("google-file", match[1])
    return (host, unquote(p.path).rstrip("/"), p.query)


def local_release_errors(repo, sha, path, key):
    """Check a public release tree if that revision is available locally."""
    if not repo:
        return []
    def git(*args):
        return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)
    if git("cat-file", "-e", sha + "^{commit}").returncode:
        # A separate public release may live in a different repository.
        return []
    entry = sha + ":" + path
    kind = git("cat-file", "-t", entry).stdout.strip()
    if kind != ("tree" if key == "repo" else "blob"):
        return [key + " does not exist at its linked release revision"]
    if key == "repo":
        files = git("ls-tree", "--name-only", entry).stdout.splitlines()
        if not any(re.fullmatch(r"README(?:\..+)?", x, re.I) for x in files):
            return ["No README in the linked code directory"]
    return []


def check_links(d, repo=None):
    links = d.get("links")
    if not isinstance(links, dict):
        return ["Missing links object"]
    parsed = {k: parse_link(links.get(k)) for k in FIELDS}
    errors = [k + " needs a direct public HTTPS link, without secrets or a draft label"
              for k, part in parsed.items() if part is None]
    urls = [link_identity(part) for part in parsed.values() if part]
    if len(set(urls)) != len(urls):
        errors.append("Use three distinct deliverables")
    alt = filled(d.get("alternate_delivery_note"))
    version = {}
    preview_ids = set()
    if PREVIEW_LIST.exists():
        preview_ids.update(re.findall(r"drive\.google\.com/file/d/([\w-]+)", PREVIEW_LIST.read_text(encoding="utf-8")))
    for key, p in parsed.items():
        if not p:
            continue
        host = p.hostname.lower()
        path = unquote(p.path).rstrip("/")
        if host in ("youtu.be", "youtube.com", "www.youtube.com", "m.youtube.com"):
            match = re.fullmatch(r"/([A-Za-z0-9_-]{11})", path) if host == "youtu.be" else None
            ids = parse_qs(p.query).get("v", []) if path == "/watch" and host != "youtu.be" else []
            ok = match or (len(ids) == 1 and re.fullmatch(r"[\w-]{11}", ids[0], re.ASCII))
            if key != "video" or not ok:
                errors.append(key + " must point to the correct individual film or file")
        elif host in ("github.com", "gitlab.com"):
            m = re.fullmatch(r"/(.+?)/(?:-/)?(tree|blob)/([0-9a-f]{40})(?:/(.*))?", path)
            if (not m or "/" not in m[1] or key == "video"
                    or key == "repo" and m[2] != "tree"
                    or key == "paper" and (m[2] != "blob" or not (m[4] or "").lower().endswith(".pdf"))):
                errors.append(key + " needs a full release SHA and the right tree or PDF path")
            else:
                version[key] = (host, m[1], m[3])
                errors.extend(local_release_errors(repo, m[3], m[4] or "", key))
                task = re.search(r"(?:^|/)tasks/(\d+\.\d+)(?:[-/]|$)", m[4] or "")
                if task and task[1] != d["problem_number"]:
                    errors.append(key + " points to a different challenge")
        elif host == "drive.google.com":
            if any("/d/" + ident in path for ident in preview_ids):
                errors.append(key + " is a known review copy, not a final deliverable")
            if not re.fullmatch(r"/file/d/[\w-]+(?:/view)?", path):
                errors.append(key + " must open an individual Drive file")
            if key != "paper" and not alt:
                errors.append(key + " needs an alternate delivery note")
        elif host == "docs.google.com":
            if key != "paper" or not re.fullmatch(r"/document/d/[\w-]+(?:/(?:view|pub|edit))?", path):
                errors.append("Use a viewer link for the Google document")
        elif not alt:
            errors.append(key + " needs an explanation of the alternate host and access check")
    if len(version) == 2 and version["repo"] != version["paper"] and not filled(d.get("separate_release_note")):
        errors.append("Reconcile code and paper revisions or document the separate release")
    return errors


def evidence_ok(repo, value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{7,40}", value):
        return False
    r = subprocess.run(["git", "-C", str(repo), "rev-parse", "--verify", value + "^{commit}"],
                       capture_output=True, text=True)
    if r.returncode or not SHA.fullmatch(r.stdout.strip()):
        return False
    contains = subprocess.run(["git", "-C", str(repo), "for-each-ref", "--contains",
                               r.stdout.strip(), "--format=%(refname)", "refs/remotes/origin/"],
                              capture_output=True, text=True)
    return contains.returncode == 0 and bool(contains.stdout.strip())


def gaps(d, repo, sealed=True):
    task = d.get("problem_number")
    folder, record = resolve_task(repo, task)
    meta = folder / "submission" / "submission.json" if folder else None
    if meta and meta.is_file() and read(meta).get("status") == "submitted":
        return ["Challenge already submitted. Check the team's receipt."]
    if str(d.get("receipt", "")).strip() or record.get("status") == "submitted":
        return ["Existing receipt or submitted record. Verify before any further handoff."]
    if record.get("evidence") == "held" or (record and not record.get("owner")):
        return ["Owner review required for a held or unassigned task"]
    errors = []
    if not filled(d.get("title")):
        errors.append("Confirm the project title")
    desc = d.get("description")
    if not filled(desc) or max(len(desc), len(desc.encode("utf-16-le")) // 2) > 500:
        errors.append("Owner description required, 500 characters maximum")
    tags = d.get("modality_tags")
    if not isinstance(tags, list) or not tags or any(x not in TAGS for x in tags):
        errors.append("Select applicable form tags")
    elif "Other" in tags and not filled(d.get("other_detail")):
        errors.append("Specify Other")
    kw = d.get("keywords", [])
    if not isinstance(kw, list) or any(not filled(x) for x in kw):
        errors.append("Use a list of keywords or an empty list")
    errors.extend(check_links(d, repo))
    if type(d.get("team_size")) is not int or d["team_size"] < 1:
        errors.append("Confirm the number of team members, lead first")
    if type(d.get("pages")) is not int or d["pages"] not in (1, 2):
        errors.append("Confirm a one- or two-page summary")
    if type(d.get("video_seconds")) not in (float, int) or not 0 < d["video_seconds"] <= 180:
        errors.append("Confirm the final movie duration, three minutes maximum")
    if d.get("results_commit"):
        if not evidence_ok(repo, d["results_commit"]):
            errors.append("Unresolved evidence commit. Verify the cleaned history")
    elif not filled(d.get("results_source_note")):
        errors.append("Provide the frozen evidence commit or identify the external evidence")
    for group, names in (("declared", DECISIONS), ("verified", REVIEWS)):
        obj = d.get(group)
        missing = [k for k in names if not isinstance(obj, dict) or obj.get(k) is not True]
        if missing:
            errors.append("Review " + ", ".join(missing))
    if sealed and d.get("review_digest") != digest(d):
        errors.append("Review this exact packet before sealing it")
    return errors


def handoff(d):
    for key, val in (("Project title", d["title"]), ("Problem number", d["problem_number"]),
                     ("Brief Project Description", d["description"]),
                     ("Modality Tags", ", ".join(d["modality_tags"])),
                     ("Other", d.get("other_detail", "")) if "Other" in d["modality_tags"] else ("", ""),
                     ("Keywords", ", ".join(d.get("keywords", []))),
                     ("Code Repository Link", d["links"]["repo"]),
                     ("Video Pitch Link", d["links"]["video"]),
                     ("Documentation / Write-up Link", d["links"]["paper"]),
                     ("Team size", d["team_size"])):
        if key:
            print(key, val, sep="\t")
    print("Use the private roster, primary contact first. Enter name, email, affiliation, role and site.")
    print("Owner reviews integrity and showcase consent on Tally. Save the confirmation ID privately.")


def main():
    os.umask(0o077)
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("command", choices=("new", "check", "seal", "handoff"))
    ap.add_argument("target", help="Task ID for new, otherwise the private JSON path")
    ap.add_argument("--out", type=Path, help="New packet only")
    ap.add_argument("--repo", type=Path, default=Path.cwd())
    a = ap.parse_args()
    repo = a.repo.expanduser().resolve()
    if a.command == "new":
        if not a.out:
            ap.error("new needs --out outside the repo")
        p = private_path(a.out.expanduser(), repo)
        save(p, scaffold(repo, a.target))
        print("Created private packet. No form action.")
        return 0
    if a.out:
        ap.error("--out applies only to new")
    p = private_path(Path(a.target).expanduser(), repo)
    d = read(p)
    errors = gaps(d, repo, a.command != "seal")
    if errors:
        print("HOLD")
        print("\n".join("- " + s for s in errors))
        return 1
    if a.command == "seal":
        d["review_digest"] = digest(d)
        save(p, d, replace=True)
        print("Recorded owner review of this version. No form action.")
    elif a.command == "handoff":
        handoff(d)
    else:
        print("Packet checks passed for owner review. No upload or submission.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print("Cannot prepare packet.", str(exc) if isinstance(exc, ValueError) else type(exc).__name__, file=sys.stderr)
        sys.exit(2)
