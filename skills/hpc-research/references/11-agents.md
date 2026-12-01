# 11 — Agent integration and operating model

Evidence: E01, E06, E08. Product-level permission design is proposed hardening.

## Agent action levels
Read-only discovery and bounded status; local authoring; staging/transfers; submit/retry; cancel/delete/change policy. Separate tool permissions. Explicit intent and approval for material compute commitments and destructive or broad actions; never infer authority from a path or previous session. Avoid arbitrary shell where typed tools suffice.

## Agent loop
Inspect -> propose plan -> verify configuration -> preview -> execute approved action -> record receipt -> observe -> classify -> recover within policy -> validate -> report. Every action includes host, root, launch, stage, attempt, resource impact, reason and evidence. Use exact shell quoting or argv, validated names, path containment, timeouts and strict host-key verification. Keep secrets in a managed credential mechanism, not logs or model context.

## Coordinating multiple agents
One coordinator owns launch identity, plan, source registry, scheduler submissions, final manifest and validation. Specialists receive nonoverlapping task/output scopes and write evidence packets (sources, commands, results, counts, checksums, unresolved issues). Coordinator merges and adjudicates. Do not allow agents to overwrite common manifests or compete for the same cache entry. For independent workloads, parallel agents may help; sequential is often simpler.

## Handoff
Persist objective, decisions, inputs, runtime, task graph, last known scheduler IDs/states, cache/checkpoint pointers, approvals, outstanding failures and next safe action. A new agent must revalidate current state instead of trusting a stale summary. Prefer compact structured metadata and exact pointers to large logs; preserve raw logs for audit.

## No silent fallback
An alternate SSH route or verified runtime, retry allocation or warm restart is operational recovery only when explicit and recorded. It must not change scientific semantics or hide failure. Escalate ambiguous or repeated failures.
