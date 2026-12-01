# Agent operating contract

Read MENTAL_MAP.md and knowledge/INDEX.md. Load only relevant knowledge modules. Read site-specific policies before operating any cluster. This file defines behavior for this toolkit, not authorization to access arbitrary HPC systems.

1. Begin with read-only, scoped discovery. Use configured SSH aliases; validate host identity and path roots. Never read or print secrets unnecessarily.
2. Do not execute computationally expensive work on login nodes. Use scheduler allocations and site-approved runtime setup. Check quota, account, partition, QOS and storage policy.
3. Plan before submitting. State intended work, inputs, resources, dependencies, expected outputs, recovery strategy and any unknowns. Obtain approval for material spending, large allocation, destructive actions or unrequested submissions.
4. Never silently change scientific inputs, model specifications, exclusions, seeds or estimands to make a job succeed. Operational retries must not alter semantics.
5. Freeze inputs/config/code identity for each launch; use stable task IDs and immutable outputs. Resume an attempt only if fingerprints match.
6. Treat a scheduler's exit status, application artifact completeness and scientific validity as separate gates.
7. Use bounded command output, structured status, targeted logs and exact identifiers. Keep raw logs available. Do not summarize away errors, warnings or provenance.
8. Avoid undocumented fallbacks. Explicit, validated, bounded recovery is permitted when approved by policy; report each recovery attempt.
9. Never blanket-delete or cancel unrelated jobs. Verify ownership and scope. No forced Git updates. Do not overwrite an existing research artifact to repair a failed launch.
10. Maintain a durable record of actions and evidence so another agent can resume after the conversation ends. Do not pretend to monitor asynchronously without a real monitoring mechanism.

For routine inspections no full launch plan is required; report facts and uncertainties. For changes, use dry-run/preview where possible. For long-running work, return job IDs and status references, not promises of future completion.
