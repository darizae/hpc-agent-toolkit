# 07 — Checkpointing, resume and explicit recovery

Evidence: E02, E04, E05.

## Checkpoint granularity
- Stage checkpoint: durable outputs after a materialization or merge.
- Task checkpoint: independent validated shard/model output; rerun missing/invalid tasks only.
- Fit-step checkpoint: full/null models, estimation variants and diagnostics stored separately.
- Optimizer checkpoint: best/current parameter vector, objective values, evaluation count, model/formula, optimizer settings, input identity and timestamp. Save periodically (previous code every 25 deviance evaluations; tune by overhead and interruption risk).
- Exact continuation requires full algorithm state, random state and compatible runtime. Restarting an optimizer with saved best parameters is a **warm restart**, not exact continuation. Validate checkpoint compatibility, feasibility and finite values before use.

Serialize to a temporary file then publish atomically. Save to durable storage and verify readability. Record progress separately. For scheduler time-limit signals, implement tested graceful checkpoint behavior where supported; do not depend on getting a signal during OOM or node failure.

## Recovery job graph
Smoke --afterok--> primary array --afterany--> recovery --afterok--> validated aggregation.
Recovery waits for accounting evidence, checks expected task IDs and validates artifacts; if everything is complete, exits without recomputation. Otherwise retries only unresolved tasks, preserving compatible completed work. If original downstream dependencies cannot be satisfied, explicitly reconstruct or replace only owned pending downstream jobs. Keep primary and replacement job IDs, reason and attempt history. For afterany aggregation, reducer must enforce completeness itself and exit nonzero if unsatisfied.

## Failure decision table
| Failure | Agent response |
|---|---|
| TIMEOUT | Verify checkpoints; increase walltime within approved bounds or reduce task size |
| OUT_OF_MEMORY | Examine MaxRSS and logs; reduce chunk/process count or request justified RAM |
| NODE_FAIL/PREEMPTED | Check committed outputs; retry missing tasks with same semantic identity |
| DependencyNeverSatisfied | Inspect prior jobs and output ledger; rebuild dependency chain, not blind resubmit |
| Package/runtime error | Repair and revalidate runtime, then resume only compatible work |
| Invalid data/schema | Stop, report exact offending artifact; fix inputs in new version |
| Nonconvergence/bad Hessian | Scientific decision, not infrastructure retry; preserve diagnostics |
| Unknown submission outcome | Reconcile scheduler and durable submission intent before retry |
| User cancellation | Do not automatically override user intent |

Bound attempts and allocation; no infinite retries. Avoid hidden scientific fallbacks. A changed optimizer, random-effect structure, family, data exclusion or seed is an explicit new model variant, not a silent recovery. A rejected warm start may use a documented default start only when allowed and logged. Stop for deterministic failures or ambiguous evidence.

## Pitfalls inherited from earlier code
Accounting can lag; absence of rows does not mean success or failure. Checking only returned states can miss expected array elements. A retry array that launches every task is acceptable only if workers validate and skip completed results. Never cancel all account jobs. Verify downstream ownership and scheduler state before targeted cancellation.
