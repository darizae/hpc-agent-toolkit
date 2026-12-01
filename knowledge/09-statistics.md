# 09 — Large-scale statistical analysis

Evidence: E02, E04, E05, E08.

## Separate materialization from fitting
Create a frozen analysis-ready dataset from validated source tables, with stable IDs, units, missingness policy, time zone, transformations, inclusion/exclusion rules, group structure and window boundaries. Store intermediate tables with schema and row counts. Reuse the same input across model comparisons only where statistically appropriate.

## Model execution plan
Enumerate independent model IDs and explicit formulas, family/link, offsets, fixed/random effects, optimizer, estimation mode, seed, contrasts, diagnostic settings and fit acceptance criteria. Separate full/null fits, estimation variants, sensitivity analyses and diagnostic computations into individually cacheable steps. Do not change formulas or simplify random effects just to make an allocation finish. Preserve alternative models under distinct IDs with rationale.

Smoke: small deterministic representative subset covering groups and boundary cases; validate formula/design matrix, packages and outputs, but do not infer full-data convergence or scientific results. Pilot on realistic data to estimate resource demand.

## Diagnostics
Collect convergence code, warnings, singular/boundary fits, gradients, Hessian definiteness, effective sample size/identifiability where applicable, residual diagnostics, temporal/spatial autocorrelation, overdispersion, and numerical instability. For mixed models, compare models using appropriate estimation modes and same observations where required; record model comparison rationale. For count models, check dispersion/zero counts, offsets and simulated residuals where appropriate. Methods depend on the statistical model; no universal pass threshold.

A fit object with a successful exit can still be statistically unacceptable. Preserve failed fits, warnings and diagnostics; scientific model changes require review. Keep scheduler status, fit status and scientific acceptance separate.

## Sensitivity and reporting
Plan sensitivity axes, immutable model grid, deterministic seeds, exact dataset hashes and comparable outputs. Avoid accidental multiple-testing or selective reporting. Aggregate all expected model IDs, record missing/failed models and denominator changes. Publish effect sizes, uncertainty, sample counts, model specifications and diagnostics, not only p-values. Recreate figures/tables from validated outputs without rerunning expensive fits.

## Time-series and grouped data
Avoid leakage across partitions or train/test groups. Use defined intervals, inclusivity and timezone, full-window containment, explicit missingness, lag resets across excluded periods, and stable sorting. When changing inclusion rules, rebuild dependent inputs and compare counts; keep upstream corpus intact.
