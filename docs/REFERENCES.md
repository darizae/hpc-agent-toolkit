# Open-source packaging and integration study

Reviewed 2026-12-01. Public documentation and README pages, not installed or benchmarked competitors. Features summarized in original language; no third-party source code or assets vendored. Verify licenses and pin upstream revisions before adopting any dependencies.

| Reference | Observed pattern | Decision for this toolkit |
|---|---|---|
| [ursa-bifrost](https://ucr-research-computing.github.io/ursa-bifrost/) | Single CLI/MCP executable, concise product page, read-mostly tools, opt-in mutations | Explain value immediately; separate inspection from approved execution |
| [ETH Euler HPC MCP](https://github.com/gbrlpzz/eth-euler-hpc-mcp) | CLI + MCP + skill, validators and cluster-specific limits | Three independently usable entry points and pure policy tests |
| [RIKEN Rikyu-Agent](https://github.com/RIKEN-RCCS/Rikyu-Agent) | Site-specific package layered over shared core, multiple host setups, doctor and smoke checks | Generic core plus site adapters; later add native plugin wrappers, pinned installation |
| [SiloGen HPC Assistant](https://github.com/silogen/hpc-assistant) | Portable skill material, site documentation retrieval, alternative inference backends, local or on-cluster modes | Model-neutral core and cluster-specific configuration; avoid requiring inference proxy |
| [Purdue RCAC](https://docs.rcac.purdue.edu/agentic-ai/mcp_servers/) | Institutional tools over SSH, quota and storage operations | Site policies and capability discovery |
| [IrisAI](https://github.com/mskcc/IrisAI) | Skill-based routing and scientific tool selection | Progressive disclosure of knowledge, not giant all-purpose prompt |
| [Docker Skills](https://github.com/docker/skills) | Shared skills with host-specific installation options and versioned updates | Standalone skill bundle, clear matrix, generated references |
| [Vercel Skills](https://github.com/vercel-labs/skills) | Multi-host installation CLI | Evaluate as public release channel; no custom installer required initially |
| [Agent Skills standard](https://agentskills.io/specification) | SKILL.md metadata, references, scripts | Open format with self-contained reference folders |
| [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | Official transports and typed tools | Thin optional stdio adapter; HTTP only later with authentication |
| [uv](https://docs.astral.sh/uv/concepts/tools/) | Isolated Python entrypoints and pinned tool versions | Future uvx distribution; local venv now |
| [Nextflow caching](https://docs.seqera.io/nextflow/cache-and-resume) | Resume combines task hash with retained outputs | Cache identity AND artifact verification; evaluate workflow adapter |
| [Submitit checkpointing](https://github.com/facebookincubator/submitit/blob/main/docs/checkpointing.md) | Callable-based checkpoint/requeue contract | Evaluate integration rather than rebuilding scheduler plumbing |

## Design implications
The market already contains capable HPC MCP tools. Our proposed focus is end-to-end statistical research execution: decomposition, semantic caches, recoverability, scientific acceptance and reproduction. This is a hypothesis, not a claim of feature absence in other tools.

## Presentation patterns
Front-load one sentence of value, one safe command, visible preview status, a simple architecture diagram, agent compatibility and separate detailed docs. Put long policies and internal rationale behind links. Use a real terminal recording from the synthetic demo rather than illustrative fabricated results. Provide machine-readable examples and an explicit security model.

## Follow-up research
Evaluate existing workflow adapters (Nextflow, Snakemake, Parsl, Submitit), upstream scheduler adapters and licenses. Measure integration overlap and maintenance cost before choosing a dependency. Compare host skill and MCP support by tested version, not brand logos. Consider an upstream contribution instead of duplicating mature components.
