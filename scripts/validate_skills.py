"""Validate catalog and skill structure; does not test agent behavior."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
names = set()
paths = set()
for entry in catalog["skills"]:
    name = entry["name"]
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name), name
    assert name not in names, name
    names.add(name)
    expected = f"skills/{name}/SKILL.md"
    assert entry["path"] == expected, expected
    paths.add(expected)
    content = (ROOT / expected).read_text(encoding="utf-8")
    assert content.startswith("---\n"), expected
    front = content.split("---\n", 2)[1]
    assert f"name: {name}\n" in front, expected
    assert f'description: {entry["description"]}\n' in front, expected
    assert all(f"## {section}" in content for section in ("Workflow", "Output", "Acceptance checks")), expected
actual = {p.relative_to(ROOT).as_posix() for p in (ROOT / "skills").glob("*/SKILL.md")}
assert paths == actual, (paths - actual, actual - paths)
print(f"PASS: {len(names)} skill structures validated")
