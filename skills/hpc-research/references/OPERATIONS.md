# Operational playbooks

## A. Routine inspection
1. Confirm host alias and authorized scope.
2. Read-only inspect hostname, path, scheduler, job IDs and selected metadata.
3. Return exact paths/status, evidence time and unknowns. Do not download large data or submit jobs.

## B. First full analysis
1. Discover cluster profile, permissions and quotas.
2. Define input identity, scientific spec, expected outputs and validation contract.
3. Choose DAG, partitioning and resource estimates; prepare launch directory and code/runtime snapshot.
4. Dry-run transfer; verify runtime on compute node; smoke and pilot.
5. Review total demand, concurrency and recovery plan; obtain authorization if needed.
6. Submit using durable intent/receipt; persist job IDs/dependencies.
7. Reconcile scheduler and task ledger, inspect bounded logs. Retry only compatible missing work within policy.
8. Validate all outputs and scientific diagnostics; pull selected artifacts and report remaining limitations.

## C. Interrupted analysis
Read launch manifest and task ledger; check fingerprints. Obtain scheduler terminal evidence and exact expected tasks. Classify failure. Preview missing/invalid tasks. Confirm approved retry budget. Resume from compatible checkpoints or completed artifacts; create new launch if scientific specification changed. Reconcile downstream dependencies. Verify reducer cannot succeed with missing tasks.

## D. Data transfer
Resolve source and destination, root containment, file counts and estimated size. Choose include/exclude rules; dry-run. Transfer with partial resume. Verify expected bytes/digests, record receipt. Keep source unchanged; do not recursively delete.

## E. Environment drift
Compare expected and actual interpreter path, import source, shebang, R libraries/modules and package versions. Recreate isolated environment if necessary. Test on compute node. Never silently switch environments mid-launch. Decide whether existing cache artifacts are compatible; record reasoning.

## F. Handoff and archive
Freeze output contract, final source and environment, checksums, row counts and scientific diagnostics. Build portable paths and external data registry. Run independent reproduction smoke. Record unverified or excluded stages. Provide exact launch and artifact pointers.

## G. Troubleshooting shortcuts
| Symptom | First evidence |
|---|---|
| Job stuck pending | squeue reason, partition/account/QOS/time request |
| Job vanishes from queue | sacct including expected array tasks, exit code |
| No progress file | log tail, heartbeat, job state, path/permissions |
| Fits taking hours | objective trace, CPU usage, checkpoint timestamp |
| OOM | accounting MaxRSS, task size and worker count |
| Unexpected cache hit | key/input digest/schema/code comparison |
| Partial results | expected IDs vs validated task outputs, reducer contract |
| Slow status page | metadata index vs repeated recursive scans |
| Noninteractive command missing | actual shell startup and module path |
| Failed transfer | scope, disk quota, partial files and rsync exit code |
