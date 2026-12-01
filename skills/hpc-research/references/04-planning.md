# 04 — Workload classification and resource planning

Evidence: E02, E03, E05, E07. Resource numbers are illustrative prior experience, not universal defaults.

| Workload | Execution shape | Decision |
|---|---|---|
| Small status/path inspection | Login read-only | Bounded CPU, I/O and output |
| Debug requiring runtime/data | Interactive compute allocation | Short explicit reservation |
| One serial materialization | Single batch job | RAM and I/O sized to pilot |
| Independent files/partitions | Job array | Stable manifest and concurrency cap |
| Parameter/model grid | Grouped array batches | Reuse expensive common context |
| Long statistical fit | Single task per model or group | Checkpoint fit stages, time budget |
| Independent branches | DAG with parallel branches | Separate outputs and dependencies |
| GPU-capable training | GPU allocation | Only if code actually supports GPU |
| Tightly coupled distributed work | MPI/distributed adapter | Not yet implemented; site-specific |

## Resource sizing
1. Profile representative tasks including large/skewed inputs; estimate walltime, peak RSS, CPU utilization, I/O throughput and accelerator memory if relevant.
2. Choose the smallest allocation that safely fits workload; allow explicit headroom. Scale based on pilot/accounting rather than row count alone. Fits with different random effects may scale nonlinearly.
3. Distinguish cpus-per-task from ntasks, nodes, memory per node versus per CPU, and concurrency from cores per task. Check site rules.
4. Choose chunks long enough to amortize scheduler/startup cost but short enough to retry cheaply. Avoid huge arrays of tiny jobs, excessive metadata operations, and starvation from over-requested resources.
5. Estimate aggregate demand: concurrency times per-task CPUs/RAM; total core-hours roughly sum of task CPU allocations times elapsed hours. This is planning, not measured billing.
6. Record rationale, resource ceiling, pilot measurements, retry limit and approval. Re-evaluate on OOM/timeouts from evidence.

## Illustrative profiles
Light: 2 CPUs, 8 GB, 20 min, concurrency 1. Heavy: 4 CPUs, 16 GB, 2 h, concurrency 8. High-memory materialization: 4 CPUs, 64 GB, 48 h. Long fit: 4 CPUs, 64 GB, 48 h, concurrency 3. File extraction: 8 CPUs, 32 GB, 8 h, concurrency 4. These reflect previously configured workloads; they are not benchmarked generic requirements and must not be used blindly.

Use per-stage profile selection in the plan rather than one resource request for the entire DAG. Determine which stages are CPU-bound, memory-bound, I/O-bound, GPU-bound or scheduler-overhead-bound.
