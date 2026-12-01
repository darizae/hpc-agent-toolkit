# Architecture

```mermaid
flowchart TB
    H["Human / agent host / model provider"] --> S["Portable skill: procedures"]
    H --> M["MCP / CLI: typed operations"]
    M --> C["Provider-independent execution core"]
    S -. guides .-> M
    C --> D["Local synthetic adapter (implemented)"]
    C -. planned .-> T["SSH + scheduler adapter"]
    C -. planned .-> W["Launch registry / cache / recovery / validation"]
```

Current implementation: CLI and optional MCP call the same deterministic local demo functions. No general scheduler adapter or persistent cross-process execution service yet. The broader design is in [product architecture](../design/PRODUCT_ARCHITECTURE.md).

## Package boundaries
- `src/hpc_agent_toolkit/`: executable Python core and thin adapters, future modules for policy, scheduler, transport, persistence and validation.
- `skills/hpc-research/`: independently installable procedural knowledge. Reference copies are generated from the canonical knowledge directory.
- `integrations/`: client configuration examples only; no installed host settings.
- `knowledge/`: canonical extraction; documented source of truth.
- `templates/`: illustrative cluster and launch contracts, not actual credentials.
- `tests/`: local deterministic tests, no account or allocation required.

Keep agent prompts separate from enforcement. Future resource caps, path boundaries, approval and idempotency must be validated in code. Tool schema descriptions do not enforce security.
