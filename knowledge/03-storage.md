# 03 — Data, filesystem and transfers

Evidence: E01, E02, E03, E06, E08.

## Storage topology
Home: small configs and code. Shared project: durable inputs, outputs and launches; respect site quota and group policy. Scratch: temporary fast storage with retention limits; stage checkpoints to durable storage before allocation ends. Node-local scratch: only if visible to intended job and outputs are copied back. Never assume a path visible on login is mounted on compute.

Use logical root keys and relative paths; resolve machine-specific roots in config. Preserve original absolute paths only in private provenance where appropriate. Validate path containment including symlink escapes, traversal and user-controlled identifiers.

## Transfer strategy
- Sync code, launch manifests, inputs and outputs separately. Exclude .git when staging bundles, virtual environments, caches, build products and large data not selected by the transfer plan.
- Start uncertain transfers with rsync dry-run; examine file list, size, destination, trailing slash semantics and permissions. Use partial transfers and checksum verification where appropriate; checksum scans can be expensive.
- Do not use broad --delete, --remove-source-files or destructive mirror operations. A disposable versioned staging directory may have a separately approved cleanup policy.
- Transfer remote-to-remote or within the cluster when possible instead of routing large data through the workstation.
- Pull compact progress, submissions and targeted logs while jobs run; pull tables/reports/figures and selected caches after validation. Full cache/raw retrieval should be explicit.
- Never download credentials or raw sensitive inputs merely for agent inspection.

```bash
rsync -a --partial --protect-args --dry-run --exclude '.venv/' --exclude '__pycache__/' ./ "$HPC_HOST:$REMOTE_STAGE/"
# Remove --dry-run only after verifying the destination and approval.
```

## Large data handling
Use metadata inventories, Parquet partitioning, column selection, predicate pushdown, incremental readers, memory mapping and chunked hashing. Preserve stable record keys, schema, dtypes, units and timezone. Avoid cat or full JSON parse for multi-GB indexes. If format is monolithic, create an explicit indexed derivative without modifying the original.

Use a separate external data registry (root key, relative path, byte size, checksum) for huge datasets that cannot be shipped in a portable research archive.
