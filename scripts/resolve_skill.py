"""Compatibility entrypoint enforcing the same evaluation gate as activate.py."""
import argparse
import json
from pathlib import Path

if __package__:
    from .activate import resolve as _resolve
else:
    from activate import resolve as _resolve

ROOT = Path(__file__).resolve().parents[1]


def resolve(name, root=ROOT, allow_candidate=False):
    return _resolve(Path(root), name, evaluation=allow_candidate)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("name")
    p.add_argument("--allow-candidate", action="store_true", help="Explicit opt-in for evaluation only")
    args = p.parse_args()
    print(json.dumps(resolve(args.name, allow_candidate=args.allow_candidate), indent=2))
