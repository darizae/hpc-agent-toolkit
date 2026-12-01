# Validation record — 0.1.0

Checked 2026-12-01 on a local macOS workstation.

| Check | Result |
|---|---|
| CLI source execution with Python 3.15.2 | PASS |
| Local deterministic unit tests (Python 3.15.2 and 3.13) | 3/3 each |
| Isolated install from checkout with optional MCP | PASS (Python 3.13, MCP SDK 1.30.0) |
| Independent stdio MCP session | PASS: initialize, list tools, call toolkit_info, demo_plan, demo_run |
| Synthetic partition and recovery | PASS: 120 rows, four shards, two reused and two computed on retry |
| Independent centered serial regression reference | PASS (tolerance 1e-10) |
| Invalid cache metadata, modified data and malformed JSON | PASS (unit test) |
| Skill reference synchronization, config parsing, documentation links and version alignment | PASS |
| Skill zip integrity | PASS |
| Local wheel build | PASS |

See [actual redacted demo output](../showcase/demo-result.json). The interruption is deliberately simulated in the same process, not a killed scheduler job or a cross-process restart. The demo is not a general statistical engine or performance benchmark.

## Host compatibility (separate from protocol test)
Codex, Claude Code and Gemini CLI setup instructions are based on their official docs. Their end-to-end installation and interaction with a live model have not been tested; no host configuration was modified. OpenCode and other compatible/custom hosts remain integration targets. GLM and DeepSeek are model/provider targets rather than distinct toolkit transports; no provider/model combination has been certified. Linux/Windows CI has not run. No real HPC, actual preemption, remote scheduler, distributed workload or public registry publication was tested.

## Release boundaries
The initial public preview is distributed on GitHub under MIT. Registry publication and real-cluster validation remain outside this release. See [release plan](RELEASE.md).
