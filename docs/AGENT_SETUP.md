# Connect any agent

## Model vs host vs tool
A model produces decisions and tool calls. The agent host runs the tool loop and exposes filesystem/CLI/MCP capabilities. The toolkit supplies knowledge (skill), a CLI and optional MCP adapter. There is no model SDK or API key in the toolkit. Use the provider configuration of your chosen host for GLM, DeepSeek or other models. Model tool-calling quality varies; no specific model has been certified.

## 1. Skills only (works independently of MCP)
Copy the **entire** `skills/hpc-research/` folder, including references. For example, from this repo:
```bash
mkdir -p ~/.agents/skills
cp -R skills/hpc-research ~/.agents/skills/
```
Review an existing destination before copying; do not overwrite a customized installation. Agent discovery paths and trust rules depend on host version.

| Host | Typical user-level discovery |
|---|---|
| Codex | ~/.agents/skills/ |
| Claude Code | ~/.claude/skills/ |
| Gemini CLI | ~/.gemini/skills/ |
| OpenCode | ~/.config/opencode/skills/ |
| Cursor | ~/.cursor/skills/ |
| Custom harness | Load SKILL.md and referenced files on demand |

Alternatively give a host with filesystem access the explicit path to SKILL.md. Do not require a plugin marketplace. A standalone versioned skill ZIP is available on [GitHub Releases](https://github.com/darizae/hpc-agent-toolkit/releases). A third-party skills installer is not required.

## 2. CLI or MCP
From this checkout with Python 3.11+:
```bash
python3 -m venv .venv
.venv/bin/python -m pip install '.[mcp]'
.venv/bin/hpc-agent --version
.venv/bin/hpc-agent demo
```
Set an absolute server executable path (POSIX example):
```bash
SERVER="$PWD/.venv/bin/hpc-agent-mcp"
```

Codex:
```bash
codex mcp add hpc-research -- "$SERVER"
codex mcp list
```

Claude Code:
```bash
claude mcp add --transport stdio hpc-research -- "$SERVER"
claude mcp list
```

Gemini CLI:
```bash
gemini mcp add hpc-research "$SERVER"
gemini mcp list
```

For generic MCP stdio clients, merge the example in ../integrations/mcp.example.json into the client's documented configuration; replace the placeholder with the absolute executable. OpenCode and other hosts may use a different JSON envelope: consult their documentation and use command/args, not a shell string. Restart or reload the host as required. Accept only tools and permissions you intend to use.

On Windows the venv entrypoints live in Scripts rather than bin. The demo is portable Python; future SSH/Slurm paths need separate testing.

## 3. Verify
Ask: "Call toolkit_info and demo_plan. Explain the planned stages without running anything. Then, if I approve, run demo_run and show which tasks were reused." Check mode is local-preview, live_hpc is false. Do not expect actual scheduler tools.

## 4. Other models and frameworks
OpenCode or a custom agent framework can select a compatible provider (GLM, DeepSeek, local models, etc.) and register the same MCP stdio server. See the runnable [generic MCP client example](../examples/mcp_client.py) for protocol discovery and tool calls. A tool-calling API alone is not an MCP client: add a host adapter that translates tool schemas, executes calls and returns results. CLI-only hosts can invoke hpc-agent plan/demo and parse JSON. Instruction-only hosts can use the skill without executing anything.

Future deployment option: authenticated Streamable HTTP MCP for remote/browser clients where allowed. Not implemented; never expose SSH credentials or an unrestricted remote shell over HTTP.

## Compatibility evidence
Host command syntax is based on official documentation, not a claim of end-to-end testing. An independent Python MCP client was tested against the installed server. No existing host configuration was changed. See VALIDATION.md for actual test status.
- Codex MCP: https://learn.chatgpt.com/docs/extend/mcp
- Claude Code MCP: https://code.claude.com/docs/en/mcp
- Gemini MCP: https://geminicli.com/docs/tools/mcp-server/
- Gemini skills: https://geminicli.com/docs/cli/skills/
- Agent Skills spec: https://agentskills.io/specification
- Portable skill installer: https://github.com/vercel-labs/skills
