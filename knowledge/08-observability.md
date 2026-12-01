# 08 — Scheduler and application observability

Evidence: E02, E03, E05, E06.

## State model
Launch: planned, staged, validated, submitted, running, recovering, validating, succeeded, failed, cancelled, unknown. Track each attempt separately. Scheduler state is not authoritative for scientific output. Keep application task ledger, scheduler evidence and validation verdict distinct.

Collect squeue for active/pending state and reason; sacct for terminal accounting, elapsed, exit code, resource use; scontrol for details when permitted. Scheduler data can lag, arrays can be compressed, .batch/.extern steps are not separate logical tasks. Parse machine-readable fields, preserve raw output and errors, and distinguish command failure from empty results.

```bash
squeue -h -j "$JOB_ID" -o '%i|%T|%M|%l|%R'
sacct -n -P -j "$JOB_ID" --format=JobIDRaw,State,ExitCode,Elapsed,MaxRSS,AllocCPUS
```

## Durable task records
Stable expected task IDs; stage, attempt, job/array ID, start/end UTC, last heartbeat, units completed/total, output digests, cache result, exit status, warnings, error category and log pointer. Each worker writes its own status atomically; aggregate status from exact expected identities and validate artifacts. Do not increment a shared counter without synchronization. Track failed/retried/cached/skipped distinct from successful.

Use separate stdout/stderr per job/array element (%A_%a for arrays). Emit unbuffered Python output; structured progress events for long fits; periodic objective/runtime checkpoints. Log command, version and resources but redact secrets. Use bounded tails and exact errors for agent troubleshooting. Avoid huge repetitive context dumps.

## Submission reliability
Prepare bundle and persist a submission intent before sbatch. Prefer --parsable output; validate job ID and optional cluster suffix. Persist receipt immediately. If connection breaks after submission, query scheduler by unique launch/attempt tag, user and time; do not blindly retry. Submit dependency graph in topological order; capture each dependency string and scheduler receipt.

## Polling
Use moderate backoff, stop on terminal state, do not hammer scheduler. On reconnect, read durable ledger and scheduler/accounting evidence. Surface pending reason, stale heartbeat, validated completion and unknown state. Optional background watcher is a separate real process/service, not a chat promise.
