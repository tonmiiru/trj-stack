"""Check the package structure and release fixtures. Run from any directory."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
skills = sorted(path for path in (root / "skills").iterdir() if path.is_dir())
assert skills, "At least one independently installable skill is required"
assert {"bible-create", "bible-edit"} <= {skill.name for skill in skills}
for skill in skills:
    path = skill / "SKILL.md"
    _, header, body = path.read_text().split("---", 2)
    assert f"name: {skill.name}" in header.splitlines()
    assert re.search(r"^description: .{1,1024}$", header, re.M)
    for target in re.findall(r"\]\((references/[^)]+)\)", body):
        assert (skill / target).is_file(), target
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill.name), skill.name
    assert f"skills/{skill.name}/SKILL.md" in (root / "README.md").read_text(), f"Missing skills index link: {skill.name}"
guides = [(root / "skills" / name / "references/bible-blueprint.md").read_bytes()
          for name in ("bible-create", "bible-edit")]
for guide in guides:
    assert len(re.findall(rb"^## \d+\. ", guide, re.M)) == 14
assert guides[0] == guides[1], "The bundled guides must match"
for path in root.rglob("*.md"):
    for href in re.findall(r"\]\(([^)]+)\)", path.read_text()):
        if not any(x in href for x in ("://", "#")):
            assert (path.parent / href).exists(), f"{path}: {href}"
before = (root / "examples/before/Bible.md").read_text()
after = (root / "examples/after/Bible.md").read_text()
for line in before.splitlines():
    if line.startswith(("**Open:**", "> Maintainer", "- 2026-01-05:")):
        assert line in after
assert "Run a two-week" in after and "first and second" in after
assert "No live pilot is scheduled." in after
print("Release checks passed.")
