---
name: hpc-research
description: Plan, inspect, troubleshoot, recover, and reproduce high-performance scientific computing workflows. Use for SSH/HPC, Slurm arrays, large statistical analyses, resource selection, Python/R runtimes, caches, checkpoints, provenance, or failure diagnosis.
metadata:
  version: "0.1.0"
---

# HPC research

Start by identifying the task type: routine inspection, development/runtime, new analysis, status, failure recovery, or reproducible export. Read only the relevant reference files below. Do not assume a cluster, credentials, permissions, installed tools, or a scheduler.

- For discovery and remote operations, read [access](references/01-access.md) and [storage](references/03-storage.md).
- For runtime issues, read [runtime](references/02-runtime.md).
- For planning and parallelism, read [planning](references/04-planning.md), [distributed execution](references/05-distributed.md), and [performance](references/12-performance.md).
- For interrupted work, read [caching](references/06-cache.md), [recovery](references/07-recovery.md), and [observability](references/08-observability.md).
- For scientific analysis, read [statistics](references/09-statistics.md) and [provenance](references/10-provenance.md).
- For handoffs and permissions, read [agent operating model](references/11-agents.md) and [playbooks](references/OPERATIONS.md).

## Operating sequence
1. Establish authorized scope and verify the site profile read-only. Keep heavy computation off login nodes.
2. For a new analysis, identify immutable inputs, task graph, output contract, runtime, measured or estimated resource demand, checkpoint/retry policy, and approval.
3. Preview actions and use actual tool availability. If an HPC integration is missing, provide a plan; do not claim remote execution.
4. Require scheduler, artifact and scientific validation separately. Retry only compatible missing work within budget; never silently change statistical assumptions.
5. Record stable launch/task/attempt identities, evidence, uncertainty, and next safe action.

## Toolkit connection
If tools named toolkit_info, demo_plan, or demo_run are available, they operate on a synthetic local preview only. Call toolkit_info first. The demo uses a temporary directory, not a cluster. Do not confuse these with future live HPC tools. No API credentials are required. If no MCP client is available, this skill remains useful as documentation.

Keep secrets out of logs and prompts. Never submit unapproved expensive work, cancel unrelated jobs, or overwrite original artifacts. Do not invent success or resource estimates.
