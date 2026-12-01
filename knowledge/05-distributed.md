# 05 — Partitioning, batching and dependency graphs

Evidence: E02, E03, E05.

## Explicit task manifest
Build a deterministic table of task_id, stage_id, input identity, partition boundaries, parameter IDs, expected outputs and dependencies before submission. Freeze stable sorting and mapping from array index to task ID. Do not enumerate a mutable directory inside each worker. Array tasks are independently addressable; cap concurrency with --array=0-N%K.

## Partition strategies
- Group records by source file or shared input so decoding/loading happens once; memory-map where possible. Balance by estimated bytes, events or runtime, not only file count.
- For parameter sweeps, group models sharing expensive upstream parameters into one batch. Precompute candidate sets or design matrices; apply remaining parameter variations within the batch. Keep per-model identities and independent cache records.
- Partition by complete groups/sessions when group effects, lags or longitudinal correlations matter. Time-window computations need explicit overlap/halo and ownership rules. Boundary effects must be validated; recompute lags inside contiguous retained blocks.
- Choose one output per task, not simultaneous appends to one shared table. A final reducer checks complete expected IDs, schema, row count, uniqueness, ordering and nonoverlap before atomic publication.
- Do not split model likelihoods or correlated samples merely for parallelism; a model may need the complete dataset. Parallelize independent models or valid algorithm-defined computations instead.

## DAG
Prepare -> materialize common input -> map/shard -> merge -> model/grid -> aggregate -> diagnostics/report. Independent branches can run in parallel. Use afterok for required successful predecessors; afterany only for inspection/recovery or diagnostic reporting that explicitly validates the prior outcome. Use scheduler-supported dependencies (including element-level dependencies when genuinely appropriate); check scheduler version and dependency count limits.

A resume from a later stage must check all upstream artifact fingerprints and completion gates. A scheduler dependency alone is insufficient. Preserve launch ID, stage ID, task ID, job ID and attempt number separately. Regenerate the plan if scientific inputs or task partitioning change.
