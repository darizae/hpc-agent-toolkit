# 02 — Development and execution environments

Evidence: E02, E05, E06, E08.

## Separate authoring and deployment
Develop locally or within an allocated remote dev node. Keep an authoritative source checkout and an HPC execution checkout. For tracked deployments, verify status, branch and revision, then fast-forward only after approved changes are published. Never overwrite dirty HPC state or remove local package libraries. Alternatively stage a versioned code bundle via rsync; do not mix the two deployment models unknowingly.

## Runtime contract
- Select an explicit Python executable or environment, not ambient python. Pin language, dependencies and native libraries; capture actual versions on compute nodes.
- Rebuild venvs on the target architecture. An editable installation can silently import a different checkout; verify the imported module path and entrypoint shebang against intended source.
- For R, use an explicit Rscript and project/private R library, captured package versions, compiler/module compatibility and sessionInfo. Stage source tarballs or use approved package mirrors if compute nodes have no network.
- Initialize the site's module system in noninteractive shells. Load explicit versions. Verify paths and runtime ABI. Prefer fail-closed when required modules are missing; an alternate runtime is allowed only if declared, validated and recorded.
- Separate installing packages from parallel computation. One owner installs into a dedicated versioned library; dependent jobs start after an installation validation job. Avoid races on shared libraries.
- Capture actual executable path, package inventory/lock, module list, platform, compiler, environment flags and source identity. Redact secret values.
- Check import, CLI, input/output access, R package availability, thread settings and one tiny real-data operation on a compute node before expensive jobs.

## Development progression
Local unit tests -> small real-data smoke -> cluster preflight -> compute-node smoke -> pilot measurement -> full run. Test relative paths across platforms; validate path mapping, time zones, native dependencies and expected schemas. Avoid transferring local .venv, compiled caches or host-specific binaries.

## Threading
Set OMP_NUM_THREADS, OPENBLAS_NUM_THREADS, MKL_NUM_THREADS based on actual task allocation. For multiple processes, divide the thread budget across workers rather than giving every process the full CPU allocation. GPU availability on a login node is not evidence about the allocated compute node.
