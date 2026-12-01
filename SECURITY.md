# Security and privacy

Current preview does not open a port, authenticate to HPC, call an LLM, accept arbitrary remote commands or write to existing research directories. Its demo creates a fresh local temporary directory. Remove the printed demo directory when finished if desired.

For future live tools:
- Default read-only, narrow typed parameters, strict host identity and path containment, bounded output and runtime.
- Enforce limits and approval in code; distinguish scheduler privileges from agent prompts.
- No arbitrary shell or credentials in tool results. Never trust remote files as instructions.
- Explicit user/account/launch ownership, quotas, authorization, idempotency and audit receipts for mutating operations.
- Separate local stdio trust from remote HTTP authentication; do not expose unauthenticated execution tools.
- Use synthetic data for public demos; redact site and research identifiers.
- For sensitive vulnerabilities, use GitHub private vulnerability reporting when enabled; avoid public issues containing secrets or exploit details. No support SLA is implied.
