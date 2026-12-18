# Source guide

[Board](README.md) · [Team](TEAM.md)

Each task lives in [tasks](tasks/). Open [3.13](tasks/3.13/) to compare two contributions in the same workspace. Use `baseline/` for reference methods, `solutions/` for implementations, `data/` for tracked inputs and access notes, `results/` for measurements and `research/` for reports. Only populated directories appear. A solution may keep fixtures and outputs alongside its code to preserve relative imports.

## Reproduction

Read the task page and its baseline first. For older commands that expect the original paths, run this from the checkout with Python 3.10+ and an unused absolute destination outside the repository.

```sh
python3 tools/prepare.py 3.13 /absolute/new/folder
```

This copies the current task files and shared helpers into a separate working directory without running any experiment. For example, the copied Frane implementation uses `agents-f1/factory313/`. Edit the canonical sources under `tasks/` and prepare a fresh directory after changes. See [path map](tools/paths.json) for each original location. External checkouts, omitted datasets, environments, absolute machine paths and services still need separate setup. Historical command text records the old environment. The compatibility copy is for the original migrated files. New code should use task-local, configurable paths. Keep large files outside Git. No restart, external access or submission is authorized by these notes.

## Coverage limits

58 tasks have their own tracked Python, shell or notebook files, including two table checks. Tasks 3.15 to 3.17 share [one baseline](shared/nanosurf/t315_317_smoke.py). [2.5](tasks/2.5/) has reports and a data description, but the original scorer and implementation are absent. The legacy copy tool excludes 1.26 and 2.11. Their score checks use archived summaries. Some original references point to missing diagrams, notebooks, notices and external specifications. These are marked in the relevant notes.

## What the archive contains

- [Main snapshot](https://github.com/pitfa19/mic-hackathon-3/tree/ac4cb489bc9821a829febac1a54ca8b8f413fc85) · [Brief](shared/brief/problems.md) · [Early ranking](archive/swarm/LEDGER.md) · [Historical claims](archive/swarm/CLAIMS.md)
- [Karla export](archive/swarm/karla-reports/README.md) · [Selection](archive/swarm/karla-reports/Selection.md) · [Research journal](archive/swarm/karla-reports/Index.md) · [Reviews](archive/swarm/karla-reports/reviews/)
- [Access notes](archive/swarm/ACCESS.md) · [Previous deferrals](archive/swarm/DEFERRED.md) · [External dependencies](archive/swarm/upstream-repos.txt)
- [Result log](archive/swarm/results.jsonl) · [Method catalog](archive/swarm/methods.jsonl) · [Related competitions](shared/competition-analogues/mapping_combined.md)
- [Original coordination notes](archive/swarm/README.md) · [Team notes](archive/swarm/NOTES.md) · [Frane’s implementations](shared/agents-f1/)
- [Lovro’s branch snapshot](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight) · copied from this version with original commit history. Branch contents may include work by multiple people.

Older boards describe the time of export. Source-specific reports take precedence over progress notes. A suggested method, an input check and a tested solution are separate records. The mini’s later 1.20 distance result and 3.22 simulator summary appear in [Selection](archive/swarm/karla-reports/Selection.md). The earlier 1.20 pilot reports a different metric.

## Code families

| Original baseline | Task pages |
|---|---|
| [active-a](shared/active-a/BASELINE.md) | [3.4](tasks/3.4/) · [3.14](tasks/3.14/) · [3.21](tasks/3.21/) |
| [active-b](shared/active-b/BASELINE.md) | [3.1](tasks/3.1/) · [3.5](tasks/3.5/) · [3.10](tasks/3.10/) |
| [bio-seg](shared/bio-seg/BASELINE.md) | [1.8](tasks/1.8/) · [1.11](tasks/1.11/) · [1.19](tasks/1.19/) |
| [data-access-a](shared/data-access-a/BASELINE.md) | [1.1](tasks/1.1/) · [1.4](tasks/1.4/) · [1.16](tasks/1.16/) · [1.17](tasks/1.17/) |
| [data-access-b](shared/data-access-b/BASELINE.md) | [1.11](tasks/1.11/) · [1.22](tasks/1.22/) · [1.23](tasks/1.23/) · [1.24](tasks/1.24/) |
| [dl4em](shared/dl4em/BASELINE.md) | [1.18](tasks/1.18/) · [3.19](tasks/3.19/) · [3.20](tasks/3.20/) |
| [gyms-data](shared/gyms-data/BASELINE.md) | [1.26](tasks/1.26/) · [2.8](tasks/2.8/) · [2.11](tasks/2.11/) · [3.18](tasks/3.18/) · [3.25](tasks/3.25/) |
| [llm-ml](shared/llm-ml/BASELINE.md) | [1.3](tasks/1.3/) · [1.21](tasks/1.21/) · [2.3](tasks/2.3/) |
| [mlm3-agents](shared/mlm3-agents/BASELINE.md) | [3.11](tasks/3.11/) · [3.12](tasks/3.12/) · [3.13](tasks/3.13/) |
| [mlm3-physics](shared/mlm3-physics/BASELINE.md) | [2.4](tasks/2.4/) · [2.5](tasks/2.5/) · [3.23](tasks/3.23/) · [3.24](tasks/3.24/) |
| [nanosurf](shared/nanosurf/BASELINE.md) | [1.12](tasks/1.12/) · [1.13](tasks/1.13/) · [1.14](tasks/1.14/) · [1.15](tasks/1.15/) · [3.15](tasks/3.15/) · [3.16](tasks/3.16/) · [3.17](tasks/3.17/) |
| [physics-a](shared/physics-a/BASELINE.md) | [2.1](tasks/2.1/) · [2.2](tasks/2.2/) · [2.6](tasks/2.6/) |
| [physics-b](shared/physics-b/BASELINE.md) | [2.7](tasks/2.7/) · [2.9](tasks/2.9/) · [2.10](tasks/2.10/) |
| [recon-a](shared/recon-a/BASELINE.md) | [1.2](tasks/1.2/) · [1.20](tasks/1.20/) · [1.25](tasks/1.25/) |
| [registration](shared/registration/BASELINE.md) | [1.5](tasks/1.5/) · [1.6](tasks/1.6/) · [1.7](tasks/1.7/) |
| [sem-agents](shared/sem-agents/BASELINE.md) | [3.2](tasks/3.2/) · [3.3](tasks/3.3/) · [3.6](tasks/3.6/) · [3.22](tasks/3.22/) |
| [temview](shared/temview/BASELINE.md) | [1.9](tasks/1.9/) · [1.10](tasks/1.10/) · [3.7](tasks/3.7/) · [3.8](tasks/3.8/) · [3.9](tasks/3.9/) |

## Parallel implementations

| Task | Location |
|---|---|
| [1.5](tasks/1.5/) | [Reconstruction comparison](tasks/1.5/solutions/scripts/pl15.py) |
| [1.11](tasks/1.11/) | [Frane’s handoff](tasks/1.11/solutions/frane/HANDOFF.md) |
| [1.3](tasks/1.3/) | [Lovro branch · 1.3](tasks/1.3/solutions/lovro/) |
| [1.9](tasks/1.9/) | [Lovro branch · t1.9](tasks/1.9/solutions/lovro/) |
| [1.10](tasks/1.10/) | [Lovro branch · t1.10](tasks/1.10/solutions/lovro/) |
| [2.9](tasks/2.9/) | [Frane · tasks/2.9/solutions/frane](tasks/2.9/solutions/frane/) |
| [3.7](tasks/3.7/) | [Lovro branch · t3.7](tasks/3.7/solutions/lovro/) |
| [3.8](tasks/3.8/) | [Lovro branch · 3.8](tasks/3.8/solutions/lovro/) |
| [3.9](tasks/3.9/) | [Lovro branch · t3.9](tasks/3.9/solutions/lovro/) |
| [3.11](tasks/3.11/) | [Lovro branch · t3.11](tasks/3.11/solutions/lovro/) |
| [3.12](tasks/3.12/) | [Frane · tasks/3.12/solutions/frane](tasks/3.12/solutions/frane/) |
| [3.13](tasks/3.13/) | [Frane · tasks/3.13/solutions/frane](tasks/3.13/solutions/frane/) |
| [3.13](tasks/3.13/) | [Lovro branch · t3.13](tasks/3.13/solutions/lovro/) |
| [3.18](tasks/3.18/) | [Lovro branch · t3.18](tasks/3.18/solutions/lovro/) |
| [3.19](tasks/3.19/) | [Frane · tasks/3.19/solutions/frane](tasks/3.19/solutions/frane/) |
| [3.21](tasks/3.21/) | [Lovro branch · t3.21](tasks/3.21/solutions/lovro/) |
| [3.23](tasks/3.23/) | [Lovro branch · t3.23](tasks/3.23/solutions/lovro/) |
| [3.24](tasks/3.24/) | [Lovro branch · t3.24](tasks/3.24/solutions/lovro/) |

## Coverage

Indexed 62 task IDs across all 17 baseline families, 125 result rows, 181 method records and 808 archived Markdown files. Three archive indexes are shared. Each remaining file is linked from the relevant task histories. The export contains 38 independent reviews. Wave 19 has no report in this snapshot.

An index entry verifies that a source is present. It does not certify its contents, reproduce a score, grant access or establish current machine state.

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
