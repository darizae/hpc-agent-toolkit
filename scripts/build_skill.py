"""Build a deterministic, self-contained Agent Skill zip."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parents[1]
skill = root/"skills/hpc-research"
version = (root/"VERSION").read_text().strip()
dist = root/"dist"
dist.mkdir(exist_ok=True)
target = dist/f"hpc-research-{version}.zip"
files = sorted(p for p in skill.rglob("*") if p.is_file())
with ZipFile(target, "w", compression=ZIP_DEFLATED) as z:
    for p in files:
        info = ZipInfo(p.relative_to(skill.parent).as_posix(), date_time=(2026, 1, 1, 0, 0, 0))
        info.compress_type = ZIP_DEFLATED
        info.external_attr = 0o100644 << 16
        z.writestr(info, p.read_bytes())
with ZipFile(target) as z:
    assert z.testzip() is None
    assert "hpc-research/SKILL.md" in z.namelist()
print(f"Built {target.relative_to(root)} ({len(files)} files)")
