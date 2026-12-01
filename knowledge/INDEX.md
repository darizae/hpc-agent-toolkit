# Knowledge index

Each module contains patterns extracted from prior HPC work and recommended safeguards where the original implementation is incomplete. See ../provenance/EXTRACTION.md for evidence labels.

| ID | Module | Load when |
|---|---|---|
| 01 | [Access and cluster discovery](01-access.md) | SSH, site policy, permissions |
| 02 | [Development and runtime](02-runtime.md) | Python/R, modules, dependencies |
| 03 | [Storage and transfer](03-storage.md) | Data layout, rsync, large files |
| 04 | [Workload and resource planning](04-planning.md) | Choosing execution strategy |
| 05 | [Partitioning and task graphs](05-distributed.md) | Arrays, shards, DAGs, temporal windows |
| 06 | [Caching and concurrency](06-cache.md) | Reuse, locking, invalidation |
| 07 | [Checkpoints, recovery and failover](07-recovery.md) | Timeouts, failed tasks, optimizer state |
| 08 | [Scheduler and observability](08-observability.md) | Status, logs, accounting, progress |
| 09 | [Statistical research workflow](09-statistics.md) | Model fitting and scientific QA |
| 10 | [Provenance and reproducibility](10-provenance.md) | Manifests, verification, archive |
| 11 | [Agent operating model](11-agents.md) | Multi-agent, permissions, handoff |
| 12 | [Performance engineering](12-performance.md) | Profiling, memory, I/O, threading |
