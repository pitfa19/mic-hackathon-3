#!/bin/sh
# F1 helper: commit F1's own paths on branch frane, merge the latest main in, push frane. Usage: sh swarm/push.sh "message"
set -e
cd "$(dirname "$0")/.."; [ "$(git branch --show-current)" = frane ] || { echo "not on branch frane"; exit 1; }
git add agents-f1 bio-seg/bm111 swarm/NOTES.md swarm/results.jsonl swarm/methods.jsonl swarm/push.sh
git diff --cached --quiet || git commit -qm "$1"
git fetch -q origin; git rev-parse -q --verify origin/frane >/dev/null && git merge -q --no-edit origin/frane
git merge -q --no-edit origin/main; git push -q -u origin frane; git status -sb | head -2; git log --oneline -4
