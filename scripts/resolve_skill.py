"""Return a local skill only when catalog status and content hash meet policy."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def resolve(name, root=ROOT, allow_candidate=False):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("Invalid skill name")
    entries = json.loads((root / "catalog.json").read_text(encoding="utf-8"))["skills"]
    matches = [x for x in entries if x["name"] == name]
    if len(matches) != 1:
        raise ValueError("Missing or duplicate skill")
    entry = matches[0]
    expected = f"skills/{name}/SKILL.md"
    if entry["path"] != expected:
        raise ValueError("Unexpected catalog path")
    path = (root / expected).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError("Path escapes repository")
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if entry["status"] == "approved":
        if entry.get("sha256") != digest or not entry.get("evaluation"):
            raise ValueError("Approved skill lacks matching hash or evaluation")
    elif not (allow_candidate and entry["status"] == "candidate"):
        raise ValueError("Skill not approved")
    return {"name": name, "version": entry["version"], "status": entry["status"],
            "sha256": digest, "content": data.decode("utf-8")}

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("name")
    p.add_argument("--allow-candidate", action="store_true", help="Explicit opt-in for evaluation only")
    args = p.parse_args()
    print(json.dumps(resolve(args.name, allow_candidate=args.allow_candidate), indent=2))
