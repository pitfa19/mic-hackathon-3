#!/bin/sh
# F1 helper: log, commit F1's own paths, rebase, push. Usage: sh swarm/push.sh "message"
cd "$(dirname "$0")/.." && git add bio-seg/bm111 swarm/NOTES.md swarm/results.jsonl swarm/methods.jsonl swarm/CLAIMS.md swarm/push.sh && git commit -qm "$1"
git pull --rebase -q && git push -q; git status -sb | head -2; git log --oneline -4
