"""Check version alignment, standalone skill references and local documentation links."""
import json
import re
import tomllib
from pathlib import Path

root = Path(__file__).resolve().parents[1]
version = (root/"VERSION").read_text().strip()
assert tomllib.loads((root/"pyproject.toml").read_text())["project"]["version"] == version
assert f'__version__ = "{version}"' in (root/"src/hpc_agent_toolkit/__init__.py").read_text()
assert f'version: "{version}"' in (root/"skills/hpc-research/SKILL.md").read_text()
assert f"## {version} " in (root/"CHANGELOG.md").read_text()
refs = root/"skills/hpc-research/references"
for src in [*sorted((root/"knowledge").glob("[0-9][0-9]-*.md")), root/"playbooks/OPERATIONS.md"]:
    assert (refs/src.name).read_bytes() == src.read_bytes(), src
for folder in ("docs", "knowledge", "skills", "templates", "integrations", "showcase", "design", "provenance", "playbooks"):
    for file in (root/folder).rglob("*"):
        if file.suffix == ".json": json.loads(file.read_text())
        if file.suffix == ".toml": tomllib.loads(file.read_text())
for file in [*root.glob("*.md"), *[f for folder in ("docs","knowledge","skills","showcase","design","provenance","playbooks") for f in (root/folder).rglob("*.md")]]:
    for link in re.findall(r"\]\(([^)]+)\)", file.read_text()):
        if "://" not in link and not link.startswith("#"):
            assert (file.parent/link.split("#")[0]).exists(), (file, link)
print(f"Release {version}: version alignment, standalone references, configs and Markdown links PASS")
