# Extraction evidence and boundaries

Extracted 2026-12-01 from the existing local research code and previously inspected live HPC environment. Domain-specific inputs, identifiers, private paths, scientific findings and datasets are intentionally excluded. Evidence labels identify source mechanisms, not formal citations or claims of complete source auditing.

| ID | Inspected source surface | Observed patterns |
|---|---|---|
| E01 | Repository AGENTS instructions, HPC access guide, login-node policy | SSH aliases, read-only discovery, fast-forward deployment, login resource limits, path validation |
| E02 | Shared analysis framework, runtime config, sync/pull wrappers | Immutable launch snapshots, resource profiles, stage/task ledger, generated array bundles, dependency graph, environment/thread bootstrap, selective retrieval |
| E03 | Feature and grid modules, cache and manifest utilities | Per-source-file sharding, grouped parameter batches, candidate reuse, hashes, advisory locks, atomic replacement, cache seeding, progress |
| E04 | R mixed-model workflows and helpers | Step-level fit/diagnostic caches, optimizer trace every N evaluations, warm start from best parameters, deterministic smoke sampling, fit status and warnings |
| E05 | Primary/failover and long-fit submission wrappers | afterok smoke gates, afterany retries, scheduler reconciliation, downstream handling, installation retry, summary jobs |
| E06 | Pipeline runtime Makefile, Slurm generator, run manager, UI remote client | Import/shebang validation, lifecycle ownership, environment setup, SSH quoting/path containment, per-run logs |
| E07 | Metadata-first performance plan and inference executors | Compact per-file/run indexes, explicit backfill, batched inference and progress |
| E08 | Archive construction specs, coordination and technical maps | Isolated staging, source registry, external data indexes, checksums, portable paths, scientific input filtering, reproduction smoke, coordinator/specialist pattern |

## Important hardening derived from the inspection
- Original shared stage progress had concurrent read-modify-write risk despite atomic JSON replacement. Prefer per-task ownership and reduction.
- Some prior cache checks relied on model/formula identity or manifest metadata without all input digests. Require complete semantic identity and artifact integrity.
- Cross-launch seeding must validate equivalence before labeling results as current.
- Some R serialization removed destination before rename; avoid the deletion gap. Multi-file publication requires a commit manifest.
- Some original recovery logic checked returned accounting rows rather than all expected IDs; distinguish lag/missing records from completion.
- Original warm starts restored parameter vectors, not full optimizer state. Do not describe as exact continuation.
- Some shell wrappers accepted ambient runtimes or used broad sync deletion; general-purpose tool should require explicit validation/authorization.
- Source framework copied some entire files into memory; use streaming/immutable references for large data.
- Original scheduler parsers sometimes suppressed command errors; preserve unknown/error states.
- Concrete resource profiles were extracted as examples, not generalized benchmark claims.

## Limitations
Focused inspection of principal source modules, wrapper scripts, configs, guidance and artifact contracts. No exhaustive historical session audit, new live cluster benchmarking, MPI implementation, full line-by-line code review or scientific recalculation. Recommendations such as typed authorization, strict idempotency and content-addressed cache hardening are proposed extensions, not already implemented or validated on every HPC filesystem.
