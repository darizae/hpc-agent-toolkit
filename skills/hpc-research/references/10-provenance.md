# 10 — Reproducibility, artifacts and archives

Evidence: E02, E03, E04, E08.

## Immutable launch structure
```text
launches/<launch_id>/
  manifest.json
  config/
  input_snapshot/
  specs/
  task_manifests/
  scheduler/
  attempts/
  progress/
  cache/
  tables/
  models/
  diagnostics/
  reports/
  checksums.sha256
```
Never overwrite a completed launch to revise scientific meaning. A retry may append attempt evidence and fill missing validated outputs within the same launch. A new specification produces a new launch. A latest alias is convenience only; never use it as immutable identity.

## Manifest minimum
Schema version, launch/stage/task/model IDs, UTC timestamps, research spec, code revision plus dirty-state diff or actual source bundle digest, dependency/lock identity, input source registry and hashes, transformations, command arguments, resource policy, seeds, expected artifacts, output schema/counts/hash, scheduler attempts, warnings and scientific validation. Record actual runtime identity, not only requested environment. Relative paths for portability; private origin paths only in controlled provenance.

For very large inputs use externally registered immutable artifacts with content hashes and storage location mapping instead of repeated copies. Stream hashing and avoid login-node load. A source hash list alone cannot reconstruct missing code; retain source snapshot or reachable revision plus patch.

## Verification gates
Structural: required files exist, schemas/keys match, all expected tasks present. Integrity: digests, row counts, uniqueness, coverage, no stale/partial output. Scientific: model diagnostics, expected invariants, sensitivity and interpretation. Portability: fresh environment install, minimal real-data reproduction, path scan, no hardcoded machine paths in consumer entrypoints. Record limitations and failures.

## Archive
Separate construction work from receiver-facing archive; exclude caches/build junk/credentials/internal scheduler logs unless required evidence. Preserve frozen scientific inputs, methods, scripts, version specs, results, figures, metadata dictionary, source-to-output map and checksums. For large external raw payloads provide root-key mapping, relative paths, size, SHA-256 and retrieval requirements. State which workflow stages can be reproduced without raw inputs. Generate manifest/checksums after final modifications; verify from clean checkout. Define checksum self-exclusion convention.
