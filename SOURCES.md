# Source guide

[Board](README.md) · [Team](TEAM.md)

Task folders are the entry points. Implementations stay at their working paths so original commands, imports and relative file references survive. Read the task page before using an old command. Many experiments require separate inputs or simulators.

## What the archive contains

- [Main snapshot](https://github.com/pitfa19/mic-hackathon-3/tree/ac4cb489bc9821a829febac1a54ca8b8f413fc85) · [Brief](_brief/problems.md) · [Early ranking](swarm/LEDGER.md) · [Historical claims](swarm/CLAIMS.md)
- [Karla export](swarm/karla-reports/README.md) · [Selection](swarm/karla-reports/Selection.md) · [Research journal](swarm/karla-reports/Index.md) · [Reviews](swarm/karla-reports/reviews/)
- [Access notes](swarm/ACCESS.md) · [Previous deferrals](swarm/DEFERRED.md) · [External dependencies](swarm/upstream-repos.txt)
- [Result log](swarm/results.jsonl) · [Method catalog](swarm/methods.jsonl) · [Related competitions](competition-analogues/mapping_combined.md)
- [Original coordination notes](swarm/README.md) · [Team notes](swarm/NOTES.md) · [Frane’s implementations](agents-f1/)
- [Lovro’s branch snapshot](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight) · the links below preserve the version used. Branch contents may include work by multiple people.

Older boards describe the time of export. Source-specific reports take precedence over progress notes. A suggested method, an input check and a tested solution are separate records. The mini’s later 1.20 distance result and 3.22 simulator summary appear in [Selection](swarm/karla-reports/Selection.md). The earlier 1.20 pilot reports a different metric.

## Code families

| Original baseline | Task pages |
|---|---|
| [active-a](active-a/BASELINE.md) | [3.4](tasks/3.4/) · [3.14](tasks/3.14/) · [3.21](tasks/3.21/) |
| [active-b](active-b/BASELINE.md) | [3.1](tasks/3.1/) · [3.5](tasks/3.5/) · [3.10](tasks/3.10/) |
| [bio-seg](bio-seg/BASELINE.md) | [1.8](tasks/1.8/) · [1.11](tasks/1.11/) · [1.19](tasks/1.19/) |
| [data-access-a](data-access-a/BASELINE.md) | [1.1](tasks/1.1/) · [1.4](tasks/1.4/) · [1.16](tasks/1.16/) · [1.17](tasks/1.17/) |
| [data-access-b](data-access-b/BASELINE.md) | [1.11](tasks/1.11/) · [1.22](tasks/1.22/) · [1.23](tasks/1.23/) · [1.24](tasks/1.24/) |
| [dl4em](dl4em/BASELINE.md) | [1.18](tasks/1.18/) · [3.19](tasks/3.19/) · [3.20](tasks/3.20/) |
| [gyms-data](gyms-data/BASELINE.md) | [1.26](tasks/1.26/) · [2.8](tasks/2.8/) · [2.11](tasks/2.11/) · [3.18](tasks/3.18/) · [3.25](tasks/3.25/) |
| [llm-ml](llm-ml/BASELINE.md) | [1.3](tasks/1.3/) · [1.21](tasks/1.21/) · [2.3](tasks/2.3/) |
| [mlm3-agents](mlm3-agents/BASELINE.md) | [3.11](tasks/3.11/) · [3.12](tasks/3.12/) · [3.13](tasks/3.13/) |
| [mlm3-physics](mlm3-physics/BASELINE.md) | [2.4](tasks/2.4/) · [2.5](tasks/2.5/) · [3.23](tasks/3.23/) · [3.24](tasks/3.24/) |
| [nanosurf](nanosurf/BASELINE.md) | [1.12](tasks/1.12/) · [1.13](tasks/1.13/) · [1.14](tasks/1.14/) · [1.15](tasks/1.15/) · [3.15](tasks/3.15/) · [3.16](tasks/3.16/) · [3.17](tasks/3.17/) |
| [physics-a](physics-a/BASELINE.md) | [2.1](tasks/2.1/) · [2.2](tasks/2.2/) · [2.6](tasks/2.6/) |
| [physics-b](physics-b/BASELINE.md) | [2.7](tasks/2.7/) · [2.9](tasks/2.9/) · [2.10](tasks/2.10/) |
| [recon-a](recon-a/BASELINE.md) | [1.2](tasks/1.2/) · [1.20](tasks/1.20/) · [1.25](tasks/1.25/) |
| [registration](registration/BASELINE.md) | [1.5](tasks/1.5/) · [1.6](tasks/1.6/) · [1.7](tasks/1.7/) |
| [sem-agents](sem-agents/BASELINE.md) | [3.2](tasks/3.2/) · [3.3](tasks/3.3/) · [3.6](tasks/3.6/) · [3.22](tasks/3.22/) |
| [temview](temview/BASELINE.md) | [1.9](tasks/1.9/) · [1.10](tasks/1.10/) · [3.7](tasks/3.7/) · [3.8](tasks/3.8/) · [3.9](tasks/3.9/) |

## Parallel implementations

| Task | Location |
|---|---|
| [1.5](tasks/1.5/) | [Reconstruction comparison](recon-a/scripts/pl15.py) |
| [1.11](tasks/1.11/) | [Frane’s handoff](bio-seg/bm111/HANDOFF.md) |
| [1.3](tasks/1.3/) | [Lovro branch · 1.3](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/1.3) |
| [1.9](tasks/1.9/) | [Lovro branch · t1.9](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t1.9) |
| [1.10](tasks/1.10/) | [Lovro branch · t1.10](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t1.10) |
| [2.9](tasks/2.9/) | [Frane · agents-f1/heat29](agents-f1/heat29/) |
| [3.7](tasks/3.7/) | [Lovro branch · t3.7](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t3.7) |
| [3.8](tasks/3.8/) | [Lovro branch · 3.8](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/3.8) |
| [3.9](tasks/3.9/) | [Lovro branch · t3.9](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t3.9) |
| [3.11](tasks/3.11/) | [Lovro branch · t3.11](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t3.11) |
| [3.12](tasks/3.12/) | [Frane · agents-f1/gui](agents-f1/gui/) |
| [3.13](tasks/3.13/) | [Frane · agents-f1/factory313](agents-f1/factory313/) |
| [3.13](tasks/3.13/) | [Lovro branch · t3.13](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t3.13) |
| [3.18](tasks/3.18/) | [Lovro branch · t3.18](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t3.18) |
| [3.19](tasks/3.19/) | [Frane · agents-f1/stop319](agents-f1/stop319/) |
| [3.21](tasks/3.21/) | [Lovro branch · t3.21](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t3.21) |
| [3.23](tasks/3.23/) | [Lovro branch · t3.23](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t3.23) |
| [3.24](tasks/3.24/) | [Lovro branch · t3.24](https://github.com/pitfa19/mic-hackathon-3/tree/20fdfedc2ab9b35381ecaaf42e23f7ac8dd02f92/lovro-overnight/t3.24) |

## Coverage

Indexed 62 task IDs across all 17 baseline families, 125 result rows, 181 method records and 808 archived Markdown files. Three archive indexes are shared. Each remaining file is linked from the relevant task histories. The export contains 38 independent reviews. Wave 19 has no report in this snapshot.

An index entry verifies that a source is present. It does not certify its contents, reproduce a score, grant access or establish current machine state.

<!-- Built by tools/board.py. Edit task.json and regenerate. -->
