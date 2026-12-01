# 06 — Caching, concurrency and reuse

Evidence: E02, E03, E04.

## Layers
1. Raw metadata/sidecar cache: avoid repeated remote reads and parsing.
2. Feature/materialization cache: reusable partitioned intermediate tables.
3. Shared expensive candidate/context cache: reuse across parameter batches.
4. Per-model fit cache: serialized estimator plus warnings, metrics and input/model identity.
5. Diagnostic cache: residual simulations, plots and derived reports, keyed separately.
6. Task completion ledger: durable evidence of valid work, not a substitute for artifact integrity.

## Semantic cache keys
Hash canonical serialized metadata: logical input IDs and content digests; relevant configuration subset; algorithm/schema version; task partition/model identity; code identity; environment or dependency identity when relevant; seed/simulation count and numerical settings. A change to downstream thresholds should not invalidate unrelated upstream feature extraction. Conversely, model formula alone is not enough to prove a fit reusable. File names, existence, timestamps and counts alone are insufficient.

## Publish protocol
1. Check validated artifact + metadata.
2. Acquire per-key lock or guarantee one writer; recheck after locking.
3. Compute into uniquely named temp file in destination filesystem.
4. Validate schema, expected keys/counts and checksum.
5. Flush as needed; use atomic replacement on same filesystem; publish completion metadata last. Readers require a matching digest/metadata and committed state.
6. Release lock; report hit/miss/invalid/recomputed with reason.
7. Verify filesystem advisory lock and rename semantics; use a different approved locking strategy if needed. Avoid unlinking destination before rename. Atomic rename does not make multiple artifacts transactional.

Use per-task ledgers and single reducer; atomic writes alone do not prevent lost updates from concurrent read-modify-write on shared progress JSON. Treat global summaries as derived. Never assume a PID is globally unique across nodes. Keep temporary files out of completion counts.

## Cross-launch reuse
Seed a new launch from previous validated artifacts only after matching full semantic identity, verifying checksums, and recording original source launch. Reuse should never relabel stale results with the new input identity. Do not overwrite immutable cache entries; quarantine corrupt outputs separately. Cache cleanup must protect active launches and referenced artifacts.

## Evidence nuance
Prior code used feature-specific hashes, source table hashes, manifest hashes, locks and atomic writes; some cache identities did not include complete input/code/runtime identity and some R writes unlinked first. Stronger requirements above are hardening, not claims about those implementations.
