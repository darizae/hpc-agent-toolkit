# Versioned implementation roadmap

Repository: https://github.com/darizae/hpc-agent-toolkit. Version 0.1.0 is an early preview, not a production HPC service. The initial name and MIT license are used for the public repository; registry publication remains a separate decision.

| Milestone | Deliverable | Release gate |
|---|---|---|
| 0.1.0 | Knowledge, self-contained skill, CLI/MCP synthetic demo | Local tests, valid docs, no live actions |
| 0.2.0 | Read-only SSH/Slurm adapter, cluster profiles, doctor | Fake transport + authorized read-only cluster smoke |
| 0.3.0 | Plan, resource bounds, dry-run staging, explicit approval, job receipts | Policy/quoting/idempotency tests; no duplicate jobs |
| 0.4.0 | Durable per-task ledger, artifact contracts, array resume and retry | Crash/concurrency/cache invalidation tests |
| 0.5.0 | Statistical Python/R fit and checkpoint adapters, workflow-engine integration | Synthetic + authorized real workload; science/compute statuses separated |
| 0.6.0 | Cross-agent installation, pinned builds, documented compatibility | Fresh-install and tool discovery tests per host |
| 1.0.0 | Public stable API, reproducibility export, security review, documentation and showcase | Independent install and demo reproduction; approved license and release |

## Packaging plan
Use Python 3.11+ and pyproject console scripts. Publish reviewed wheel/sdist to an approved registry after final naming; users can install pinned versions via pipx/uv tool/uvx. Keep MCP optional. Distribute skill separately as self-contained folder/zip; optional native Claude/Codex/Gemini manifests only after their contracts are tested. Do not bundle model SDKs or vendor-specific auth. Add lockfile for reproducible contributor development when dependency tooling chosen.

## Versioning
SemVer: breaking tool schemas or public CLI contracts -> major; additive capabilities -> minor; compatible fixes -> patch. Before 1.0 clearly document breaking changes. Track Python package, VERSION, skill metadata, changelog and eventual Git tag together. Future schema versions are independent of release versions. Release from an exact reviewed commit, build wheel/sdist and skill zip, checksum assets, record dependency licenses/SBOM, run CI. Never use unpinned main for production installs.

## Public repository checklist
Initial repository publication: MIT license, v0.1.0 tag, GitHub release assets, CI workflow and project branding. Before any registry publication verify package naming and dependency licenses; do not claim registry availability until verified. No fake adoption metrics, compatibility badges or benchmark claims.
