# 01 — Access and cluster discovery

Evidence: E01, E02, E05. Generalize site-specific shell setup, not its literal paths.

## Routine discovery
- Use a configured SSH alias, noninteractive authentication and a bounded connection timeout. Prefer the normal access route; use an explicitly configured alternate route only after diagnosing a connectivity failure.
- Verify host identity (known_hosts), effective user, hostname, working directory and canonical path resolution. Do not disable host key verification or invent a hostname.
- Inspect project/home/scratch mounts, ownership, permissions, quota, inode limits, retention and available space. A symlink may be the supported canonical entry point while resolving to a physical mount.
- Discover scheduler commands, version, accounts, partitions, QOS, job/time/array limits and allowed accelerators. Use site documentation or authorized read-only queries; some accounting commands may be unavailable.
- Use small commands and bounded results. Login nodes serve control-plane work; avoid large scans, full hashes, data loading, installs or analysis there. Interactive development that needs compute belongs in a scheduler allocation.
- Establish separate roots for source/deployment, immutable inputs, shared artifacts, per-launch work and ephemeral scratch. Check containment before writes.

## Illustrative read-only commands
```bash
ssh -o BatchMode=yes -o ConnectTimeout=15 -o StrictHostKeyChecking=yes "$HPC_HOST" 'hostname; pwd; command -v sbatch; command -v squeue'
sinfo -o '%P %a %l %D %c %m %G'
squeue -u "$USER" -o '%i|%T|%M|%l|%R'
```
Run scheduler commands in the verified cluster shell. Check access to any path separately. Do not retrieve environment variables wholesale.

## Failure classification
Authentication denied: check approved key/agent/MFA route, not repeated guesses. Host key changed: stop for verification. Timeout: check network/jump/VPN policy. Commands missing: inspect noninteractive shell startup, scheduler/module paths. Process/session limit: close only owned stale sessions or ask support. Permission/quota error: stop writes; check policy, not chmod recursion.

Keep cluster capabilities as configuration, not hardcoded vendor-specific paths. Do not infer access or permission from an old successful session.
