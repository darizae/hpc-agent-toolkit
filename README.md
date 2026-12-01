<div align="center">

<img src="assets/brand/hero.svg" width="960" alt="HPC Agent Toolkit — reliable, reproducible computational research. Plan, execute, recover, verify." />

# HPC Agent Toolkit

### Give your AI agent the operational intelligence to run reliable computational research.

**Model-independent · Portable skills · CLI · MCP**

[![Release](https://img.shields.io/github/v/release/darizae/hpc-agent-toolkit?include_prereleases&label=release&color=16897d)](https://github.com/darizae/hpc-agent-toolkit/releases)
[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/License-MIT-22a06b)](LICENSE)
[![MCP](https://img.shields.io/badge/MCP-stdio-6554c0)](docs/AGENT_SETUP.md)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-portable-16897d)](skills/hpc-research/SKILL.md)
[![CI](https://github.com/darizae/hpc-agent-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/darizae/hpc-agent-toolkit/actions/workflows/ci.yml)

[Quick start](#quick-start) · [Connect an agent](#connect-an-agent) · [How it works](#how-it-works) · [Case study](showcase/CASE_STUDY.md) · [Roadmap](ROADMAP.md)

</div>

> **Early preview (v0.1.0).** The portable knowledge skill, local statistical demo, CLI and MCP transport are available now. Live SSH/Slurm orchestration is planned, not implemented. No cluster or API key is needed for the demo.

## The idea

Submitting a batch job is only one part of computational research. An agent also needs to choose a workload strategy, preserve inputs, checkpoint work, recover from failures and verify results. This toolkit extracts those operating patterns into a portable knowledge layer and a provider-independent tool interface.

**One skill and one tool interface. Bring your own agent, model and infrastructure.**

## Quick start

Clone and try the bounded offline demo with Python 3.11+:

```bash
git clone https://github.com/darizae/hpc-agent-toolkit.git
cd hpc-agent-toolkit
git checkout v0.1.0
PYTHONPATH=src python3 -m hpc_agent_toolkit demo
```

<img src="assets/brand/recovery-demo.svg" alt="Two completed shards survive a simulated interruption; retry reuses them, completes the other two, and validates all four against a serial reference." width="850" />

The demo runs a synthetic regression on 120 observations. It simulates an interruption after two of four shards, reuses validated results, and checks the merged calculation against an independent serial reference. The image represents [recorded local output](showcase/demo-result.json), not HPC performance measurements.

Inspect a deterministic plan without writing files:

```bash
PYTHONPATH=src python3 -m hpc_agent_toolkit plan
```

Or install the CLI into an isolated environment:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install .
.venv/bin/hpc-agent demo
```

Versioned wheel, standalone skill ZIP and checksums are available from [GitHub Releases](https://github.com/darizae/hpc-agent-toolkit/releases/tag/v0.1.0). Not published to PyPI or an MCP registry.

## Connect an agent

| Interface | Use it for | Status |
|---|---|---|
| **Agent Skill** | HPC planning, resource choices, cache and recovery policies | Packaged |
| **CLI** | Local demo and machine-readable plan | Tested |
| **MCP** | Discover and call demo tools from compatible hosts | Protocol tested |
| **Live HPC adapter** | SSH, scheduler and real cluster workloads | Planned |

**Skills only:** copy the entire [hpc-research skill](skills/hpc-research/) into your agent's supported skills directory, or point an agent to its SKILL.md. The skill is self-contained and does not require the Python package.

**MCP:** install the optional adapter and register it with your host.

```bash
.venv/bin/python -m pip install '.[mcp]'
SERVER="$PWD/.venv/bin/hpc-agent-mcp"
# Choose one host:
codex mcp add hpc-research -- "$SERVER"
claude mcp add --transport stdio hpc-research -- "$SERVER"
gemini mcp add hpc-research "$SERVER"
```

See the [complete agent setup](docs/AGENT_SETUP.md) for skill paths, configuration examples, generic hosts and a verification prompt. Codex, Claude Code, Gemini CLI and other compatible hosts can use the same interface; GLM and DeepSeek models can be used via compatible agent hosts. Individual host/model integrations have not been certified.

## How it works

```mermaid
flowchart LR
    A["Your AI agent"] --> S["Skill / knowledge"]
    A --> B["MCP / CLI"]
    S -. guides .-> B
    B --> C["Provider-independent core"]
    C --> D["Local synthetic demo"]
    C -. planned .-> E["SSH / Slurm adapter"]
    E -. planned .-> F["HPC compute & storage"]
```

| Knowledge area | What an agent learns |
|---|---|
| **Infrastructure & runtime** | Safe SSH, storage, Python/R and cluster environments |
| **Execution planning** | Workload classification, resource profiles, job arrays and dependency graphs |
| **Performance** | Chunking, batching, caching, shared computations and I/O |
| **Recovery** | Checkpointing, validated reuse, retry policies and failure diagnosis |
| **Scientific integrity** | Statistical diagnostics, artifact contracts and provenance |
| **Reproducibility** | Immutable launches, manifests, checksums and portable archives |

The [mental map](MENTAL_MAP.md) and [12-domain reference library](knowledge/INDEX.md) distinguish observed research patterns from proposed safeguards. The three independent success gates are **scheduler completion**, **artifact validity** and **scientific validity**.

## Documentation

| Start here | Purpose |
|---|---|
| [Agent setup](docs/AGENT_SETUP.md) | Skill, MCP and CLI instructions |
| [Architecture](docs/ARCHITECTURE.md) | Interfaces and current implementation boundary |
| [Operational playbooks](playbooks/OPERATIONS.md) | Cluster inspection, troubleshooting and recovery |
| [Templates](docs/TEMPLATES.md) | Launch manifests, task state and handoffs |
| [Reference research](docs/REFERENCES.md) | Open-source packaging and orchestration patterns |
| [Case study](showcase/CASE_STUDY.md) | Reproducible demo and video storyboard |
| [Validation](docs/VALIDATION.md) | Actual tests, limitations and compatibility |
| [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) | Versioned development |
| [Release guide](docs/RELEASE.md) · [Contributing](CONTRIBUTING.md) | Build and development workflow |

## Safety and scope

The preview runs only a bounded synthetic local workload in a fresh temporary directory. It does not submit jobs, invoke a model API, connect to a cluster, or execute arbitrary shell commands. Future live tooling will require explicit permissions, resource caps, scoped paths and audit receipts. See [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE). Contributions are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). Brand assets are original editable vectors in [assets/brand](assets/brand/).
