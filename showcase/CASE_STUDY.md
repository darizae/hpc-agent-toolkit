# Showcase: from interrupted analysis to verified result

## Audience and thesis
Computational researchers, HPC teams, developer-tooling engineers and AI integration builders. Demonstrate that agentic research execution needs more than job submission: plans, independent tasks, validated reuse and proof of result equivalence.

## Reproducible case
Synthetic regression with 120 observations, four shards and deterministic generated values. First attempt intentionally stops after two completed shards. Second attempt validates and reuses them, computes the remaining two, merges sufficient statistics, and compares against an independent serial reference. No real HPC or real interruption is claimed; this is a simulation of orchestration and a real local computation.

Run:
```bash
PYTHONPATH=src python3 -m hpc_agent_toolkit plan
PYTHONPATH=src python3 -m hpc_agent_toolkit demo
```
See the [recorded local demo result](demo-result.json). Show the actual JSON response and workspace manifest, task records, attempt records and result. Do not present synthetic runtime as an HPC speedup.

## Loom storyboard (about 2 minutes)
| Time | Show | Narration |
|---|---|---|
| 0:00–0:12 | Repository hero + demo result | AI can submit jobs; the harder part is recovering and proving results. |
| 0:12–0:30 | Agent-independent diagram | One skill and one tool interface work across compatible hosts. |
| 0:30–0:50 | Plan JSON | Four independent shards, stable task identities, explicit validation. |
| 0:50–1:15 | Run demo | First attempt stops; retry computes only missing shards. |
| 1:15–1:35 | Result + provenance | All shards validated, result matches independent serial calculation. |
| 1:35–1:50 | Agent setup docs | Connect Codex/Claude/Gemini through MCP or use skills/CLI alone. |
| 1:50–2:00 | Roadmap | Real Slurm adapter and more advanced statistical checkpoints are next. |

Record from a clean synthetic workspace, no private paths or credentials in screen capture. Use actual host integration once tested. Export a short GIF or terminal recording only after recording, add image alt text and a transcript, link the Loom only after publishing. No fabricated URL.

## Later real-HPC case
Use a permitted public/synthetic dataset; benchmark no-cache vs resume with identical inputs and resource caps. Record task counts, elapsed/core-hours, peak RSS, repeated work avoided, cache validation, scientific equivalence and limitations. Distinguish scheduler wait from compute. Publish exact commit, workload config and anonymized logs. Do not claim multi-agent/model compatibility until tested.
