# Tally field map

Verified 18 December 2026 against the [live form](https://tally.so/r/rD64k2) and [organizer rules](https://kaliningroup.github.io/mic_hackathon_3/submissions/). One form per team per challenge. No pull request is required. The team’s preference for GitHub at a fixed revision, a two-page paper and owner voice is a workflow choice. The organizer accepts a short public code package with a README and a one- or two-page summary.

## In form order

1. **Project title**. Confirm the same title on all outputs.
2. **Problem number**. Keep the exact board number. Use 0.00 only for an off-board project.
3. **Brief Project Description**. Owner supplies two or three sentences, 500 characters maximum. Cover the problem, how the method makes a decision, the measured outcome and its scope.
4. **Modality Tags**. Select all applicable options. At least one is required. The form offers SEM/TEM/STEM, SPM/AFM, Digital Twin, AI agents, Valency MCP, Claude API credits, Student team and Other. Verify actual API-credit use, not just use of an AI coding assistant. Confirm student eligibility with the team. For a multi-person team the form specifies at least two students. Include details if selecting Other.
5. **Keywords**. Optional, comma separated.
6. **Code Repository Link**. Give a public immutable release with README, dependencies, input instructions and reproduction command. Prefer `https://github.com/OWNER/REPO/tree/40_HEX_SHA`, optionally with the exact task subdirectory. A clean project folder in the public team repo can work if it contains the release. A development page alone is insufficient. GitLab, accessible notebooks and versioned ZIPs are alternatives under organizer rules.
7. **Video Pitch Link**. Public or unlisted YouTube is preferred. Aim around two minutes and stay within three. Use one direct video URL, never an editor, playlist, folder or guide draft. If using a different host, test the actual final file without login and confirm compliance with current requirements.
8. **Documentation / Write-up Link**. Prefer the actual PDF at `https://github.com/OWNER/REPO/blob/40_HEX_SHA/paper.pdf` or a viewable Google Doc. Check page count, font rendering and sharing. A pinned PDF should correspond to the same release as the code. A repo folder cannot stand in for the paper.
9. **Team size**. List the primary contact first. Each person needs full name, email, affiliation, role and participation site. The site can be Online if true. The six roles are High-school Student, Undergraduate Student, Graduate Student, Postdoc, Faculty / Staff Researcher and Industry / Other. The first 15 members have individual groups. From 16 onwards the form requests a line per additional member. Confirm against registration privately. Do not infer the lead from task ownership.
10. **Integrity**. Owner checks public availability without sign-in or paywalls, pre-event disclosures, credit for external data, code and weights, and primary development by the team.
11. **Showcase permission**. Separate mandatory decision covering the title, description, team names and links on public event channels. If the team has not agreed, pause. Both checkboxes are required in the captured form.
12. **Receipt**. The second page is the confirmation. Save the Tally Submission ID and time privately. Never submit twice to repair an uncertain receipt.

## Extra routes

- [1.16 SPARE](https://challenge.aiscia.com/microscopy-hackathon-2/final-submission). One general entry. For each pattern, identify the portal ID, corresponding code commit, voltage, frame count and exact slots. Keep portal history distinct from Tally.
- [2.3 Cascade Hunters](https://github.com/omniscale-ai/cascade-hunters/blob/8939a6f1ddae4e637b2b1c8d1a9452294f72674d/submissions/README.md). Check the [separate result form](https://forms.gle/fUJh65WQHAHHuTGy5) and reproduce the submitted CSV. Its format check is separate from the project form.
- Check every task’s current brief. A blind prediction file, simulator action log or scoring portal may have a separate delivery rule. Never send a private payload to a public folder by default.

## Team storage

- [Team Videos](https://drive.google.com/drive/folders/1hFxR9VokEXOhs1ZyGTtMZHjGZjmCYrB3). Anyone with the link may view. Keep only explicitly cleared material, named by challenge and version. A label of DRAFT, EXCERPT or SYNTHETIC VOICE excludes the film from the final link field.
- **Restricted workspace**. 10 Review holds team-cleared drafts. 20 Approved holds versioned release copies. 30 Receipts holds confirmations. 40 Form skill contains the portable helper. Keep the private roster, protected materials and credentials outside both Drive areas.
- Before a new batch, recheck access on both destinations. Find each challenge in the [video index](videos.md). Keep three direct public URLs for each challenge. Never paste a folder URL in a deliverable field.

## Offline helper

`new` accepts either task folder layout and a pre-existing submission manifest. All contact fields remain on the owner’s device. `check` explains missing fields without printing the roster or failing URLs. Set `declared` flags only for decisions that have been reviewed. The helper requires separate human checks of identity, permission, and prior entry. The five human checks under `verified` refer to real signed-out inspection, not assumptions. After completing them run `python3 "$tool" seal PACKET --repo "$PWD"` to bind the review to the current packet. Change any field, then review and seal again. `handoff` lists the values in form order only when the packet passes. Keep that output local. The script never connects to Tally, emails anyone or submits. For other permitted delivery methods fill `alternate_delivery_note` with an explanation and verify the actual contents. Use `separate_release_note` for a distinct, verified paper revision. A video host explanation never covers a code mismatch. Enter the official Tally ID in `receipt` only after submission to suppress duplicate handoffs.
