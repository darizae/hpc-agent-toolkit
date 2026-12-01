"""Generate standalone skill references from canonical docs."""
from pathlib import Path

root = Path(__file__).resolve().parents[1]
dst = root / "skills/hpc-research/references"
dst.mkdir(parents=True, exist_ok=True)
sources = [*sorted((root/"knowledge").glob("[0-9][0-9]-*.md")), root/"playbooks/OPERATIONS.md"]
for src in sources:
    (dst/src.name).write_bytes(src.read_bytes())
print(f"Synchronized {len(sources)} reference files")
