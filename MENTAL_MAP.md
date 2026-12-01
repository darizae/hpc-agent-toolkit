# Mental map: agent-assisted HPC research

## Core abstraction
A **launch** is a versioned computational experiment, consisting of a scientific specification, frozen input identities, executable environment, directed acyclic graph (DAG), resource policy, durable task ledger, and output contract. An **attempt** is one scheduler execution of a stage/task within the launch. A **cache** is a reusable derived artifact keyed by its semantic inputs; a **checkpoint** is recoverable partial computation. A scheduler job ID identifies an attempt, not the scientific result.

```mermaid
flowchart TD
  I[Research intent] --> D[Discover site and workspace]
  D --> P[Plan stages and resources]
  P --> F[Freeze inputs and runtime]
  F --> S[Smoke test on compute node]
  S --> J[Submit dependency graph]
  J --> O[Observe scheduler and task ledger]
  O --> V{Output contract satisfied?}
  V -->|No| R[Classify failure and recover]
  R --> J
  V -->|Yes| Q{Scientific validity?}
  Q -->|No| H[Report diagnostics and request scientific decision]
  Q -->|Yes| A[Aggregate and archive]
```

## Domains and relationships
| Domain | Mental question | Primary knowledge |
|---|---|---|
| Infrastructure | Where may I act, and how? | 01 |
| Development/runtime | What exactly will execute? | 02 |
| Data/storage | Where are authoritative bytes; how do they move? | 03 |
| Planning/resources | Which job topology is appropriate? | 04 |
| Distributed work | How can work be divided without changing meaning? | 05 |
| Cache/concurrency | What can be reused safely? | 06 |
| Checkpoint/recovery | What survives interruption? | 07 |
| Scheduler/observability | What is actually happening? | 08 |
| Scientific analysis | Is the computed answer defensible? | 09 |
| Provenance/archives | Can another researcher reproduce it? | 10 |
| Agent coordination | Who may do what and how is state shared? | 11 |
| Performance | What limits throughput, memory or cost? | 12 |

## Three independent success gates
1. Scheduler: the allocation ended in the expected terminal state.
2. Application: all expected tasks/outputs exist, match identities and pass validation.
3. Science: model assumptions, convergence and diagnostics support the claims.

Never collapse these three statuses into one green indicator. A successful process can produce scientifically unacceptable results; a failed process can leave valid reusable work.

## Workload spectrum
Routine read-only operations -> small development tests -> interactive compute -> single batch jobs -> arrays -> staged DAGs -> long-running stateful optimization -> distributed/MPI workloads (future extension, not extracted implementation).

## Design split
Control plane: agent planning, policy, SSH, scheduler adapter, manifests, status and recovery. Data plane: user code and data on cluster storage, compute nodes and artifact writes. The agent should ordinarily see compact metadata rather than raw terabytes.
