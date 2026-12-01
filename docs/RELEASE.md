# Build and distribute a version

The initial preview is version 0.1.0. Distribution is through [GitHub Releases](https://github.com/darizae/hpc-agent-toolkit/releases). No PyPI or MCP registry listing is claimed.

## Build locally
With a supported Python and an isolated environment:
```bash
python3 scripts/sync_skill.py
python3 scripts/check_release.py
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 scripts/build_skill.py
python3 -m pip wheel --no-deps --wheel-dir dist .
```
The wheel is executable CLI/MCP code; the zip is an independently installable knowledge skill. The canonical full knowledge and docs remain in the project source. No need to install both if you only need one.

## Verify the optional MCP adapter
After installing `.[mcp]` in a venv:
```bash
.venv/bin/python examples/mcp_client.py --server "$PWD/.venv/bin/hpc-agent-mcp" --run-demo
```
This verifies protocol initialization, tool discovery and all three tool calls. It does not configure a particular coding agent or invoke a language model.

## Release gate
For subsequent releases: select exact reviewed commit, update VERSION/pyproject/skill metadata/changelog, run tests on supported Python/OS matrix, build sdist/wheel and skill zip, verify clean install, record SHA-256, publish a tag matching version, publish approved release notes and artifact links. Consider signing release provenance and pinning dependencies. Add native host plugins only after validating their installation and upgrade paths.

Public use should pin a release version rather than main. For example, after a real package is published, the version-pinned uvx/pipx commands can be documented. Until registry publication, use the versioned GitHub release wheel or clone the tagged checkout.
