# 12 — Performance engineering

Evidence: E02, E03, E04, E06, E07.

## Optimize the bottleneck, not the hardware
Measure elapsed, peak memory, CPU time/utilization, I/O and GPU utilization if available, per-task skew and cache hit rate. Use representative pilots and account for scheduler queue time separately from compute. Distinguish expensive input parsing, computation, model fitting, diagnostic simulation, output serialization and transfer.

- Read each common input once per task/batch; group work by shared context; avoid repeated network round-trips and file scans.
- Precompute reusable candidates/features; key by actual dependency subset. Batch parameter combinations that share context while maintaining individual model results.
- Prefer columnar storage with selected columns and row filters. Memory-map large read-only binaries when format supports it. Stream files/hashes and process bounded chunks rather than entire data payloads.
- Avoid full-file read_bytes or monolithic dataframe copies when staging large inputs; use streaming copy or immutable shared reference.
- Avoid nested parallelism: scheduler CPUs bound sum of worker threads; constrain BLAS/OMP. Choose workers and batch size using memory and measured throughput. Do not allocate GPU to CPU-only R fits.
- Cache fitted models independently of residual simulations and figures. A failed diagnostic should not force refitting an otherwise valid model.
- Use metadata-first summaries generated at completion: per-file counts, task totals, artifact index and compact status. Do not rescan all payloads on every status request. Missing indexes are explicitly backfilled, not silently rebuilt during reads.
- Aggregate per-task outputs using incremental/partition-aware merges; avoid a final reducer requiring more RAM than all upstream stages anticipated.
- Balance chunk size against scheduler overhead, shared filesystem metadata pressure and failure recovery granularity. Limit concurrent I/O-heavy tasks; stage repeated hot data locally only when site policy and capacity permit.

Record benchmark inputs, code/version, resources, runtime, peak RSS and result equality. Performance improvements must preserve scientific semantics and output contracts.
