# Product architecture (proposal, not implemented)

## Positioning
Agent integration/control plane for high-performance computational research, not a new numerical analysis engine or scheduler. Start with Slurm and SSH; retain interfaces for other schedulers and workflow engines. User code remains on compute nodes.

## Components
- Cluster profile and discovery: host alias, roots, scheduler capabilities, policy and runtime.
- Typed execution planner: stage DAG, task manifests, resource profiles, approvals, estimated allocation.
- Transport: bounded SSH, transfer preview/receipt, path validation.
- Scheduler adapter: prepare, submit, inspect, cancel owned attempts; reconcile ambiguous submissions.
- Launch registry: durable identities, manifests, immutable scientific spec and attempt ledger.
- Artifact/cache manager: fingerprints, verified publication, dependency-aware reuse.
- Recovery engine: classification, missing-task selection, checkpoint compatibility, retry budget.
- Observability: scheduler/application/scientific status, progress and compact evidence.
- Runtime adapters: Python, R, shell initially; future containers/distributed engines.
- Scientific validation adapters: artifact contracts plus domain/model-specific diagnostics.
- Export: portable provenance, checksums and reproduction bundles.

## Proposed typed operations
discover_cluster, inspect_workspace, validate_runtime, plan_launch, preview_transfer, stage_launch, validate_launch, submit_plan, inspect_launch, classify_failure, propose_recovery, resume_tasks, cancel_attempts, verify_artifacts, pull_outputs, export_reproduction. Separate read and mutation tools; no automatic scheduling on discovery. Use explicit idempotency keys and authorization scopes.

## MVP sequence
1. Read-only discovery/status + cluster profiles + durable manifest.
2. Plan/preview and deterministic Slurm scripts/arrays with manual approval.
3. Per-task ledger, artifact validation, resume and bounded recovery.
4. Statistical R/Python checkpoint adapters and provenance.
5. Multi-agent orchestration, MCP/CLI integration and portable export.
6. Additional schedulers, workflow interoperability and advanced resource optimization.

## Test strategy
Fake transport/scheduler, parser fixtures for arrays and accounting lag, duplicate submission tests, path traversal/quoting tests, crash before/after artifact publication, concurrent worker tests, stale cache invalidation, retry budget/ownership tests, synthetic statistical jobs and an authorized site-specific compute-node smoke. No live submission in unit tests.

## Non-goals
No embedded credentials, site-specific research data, silent scientific model replacement, arbitrary remote shell as sole interface, unconditional retry, or claims of scheduler-agnostic behavior before adapters are tested.
