---
name: mic3-form
description: Prepare a MIC Hackathon 3 Tally submission, verify the three public links, reconcile a challenge’s extra portal, or check a receipt. Use for form handoffs and submission readiness. Does not publish files or send forms.
---

# Prepare the MIC3 project form

[Open Team Videos](https://drive.google.com/drive/folders/1hFxR9VokEXOhs1ZyGTtMZHjGZjmCYrB3) · [Find a challenge folder](references/videos.md) · [Open the project form](https://tally.so/r/rD64k2)

**Anyone with the video library link can view its files.** Use it for approved viewing copies. Only paste an individual final film into Tally. Keep contacts, draft scripts, receipts and restricted inputs elsewhere.

1. Read the team's [mic3-submission skill](../mic3-submission/SKILL.md) if present and the task brief in a fresh checkout. Check the [official instructions](https://kaliningroup.github.io/mic_hackathon_3/submissions/) and [live Tally form](https://tally.so/r/rD64k2) before each batch. Use the published deadline of 18 December 2026 at 05:59 Zagreb time. Stop if closed. Never count on a later technical cutoff.
2. Check the team's tracker for the challenge and a prior receipt. Combine all approaches to one challenge in one team entry. Preserve IDs as strings. Check the displayed value for `2.10` and `3.10` after pasting. A portal score or local replay does not establish a Tally receipt. See [field order, team roles, link conventions and special routes](references/fields.md).
3. Identify the owner using `task.json`. Read the existing submission manifest if available. On a rewritten branch, check that the evidence commit exists, is reachable and contains the correct result files. Match old freezes by identical task trees, never by title alone. A results revision and the release revision may differ. Never push from the former checkout.
4. Work outside Git. Run the offline helper from the clean repo root, adapting the path to this skill. It creates a review packet with a blank owner description or existing draft and unchecked decisions. It does not import the team's contact information.

```sh
tool=".agents/skills/mic3-form/scripts/packet.py"
[ -f "$tool" ] || tool="$HOME/.codex/skills/mic3-form/scripts/packet.py"
python3 "$tool" new 3.12 --repo "$PWD" --out "$HOME/mic3-private/3.12.json"
python3 "$tool" check "$HOME/mic3-private/3.12.json" --repo "$PWD"

# After owner review of this exact packet and signed-out checks
python3 "$tool" seal "$HOME/mic3-private/3.12.json" --repo "$PWD"
python3 "$tool" handoff "$HOME/mic3-private/3.12.json" --repo "$PWD"
```

5. Keep the restricted review area, approved exports and receipts separate from the public video library. A public draft with a synthetic guide or an excerpt remains a preview. Link the final approved recording only. Never share patient or confidential data, credentials, team contacts, restricted inputs or unpublished originals. Retain the mini-only boundary for 1.22 and owner control of 1.11.
6. Reconcile one measured result with its scorer, test scope, comparison and limitation across README, film, PDF and description. Show the decision or operation that produced the result. If no matched baseline exists, say so. Attribute earlier work and assistance accurately. Keep scientific claims, prose, narration and team decisions with the owner.
7. For actual public links, open each signed out. Play the start and end, read both pages if present, open the pinned README, verify release contents and check dependencies. Confirm that judges can access all required inputs. A successful response code alone is insufficient. Verify extra challenge conditions separately. Record the review against the exact links with the helper's `seal` command only after a real review. Recheck after any change.
8. Run the repo package check where applicable. A positive helper check only clears the packet for owner review. Do not turn a missing comparator into a fake baseline to satisfy a checker. Keep results and team contacts outside the public repo. Show the field list and specific gaps, without exposing email addresses. Never tick consent or submit as a side effect of preparation. The owner personally reviews both required confirmations and presses Submit project.
9. Record the exact Tally Submission ID, challenge, release revision, three URLs and time in the restricted tracker. A saved confirmation with the project title and ID is the receipt. If a form times out, check the receipt before any retry. Treat other portals separately. Do not mark the project submitted from a draft, upload, or board status.
