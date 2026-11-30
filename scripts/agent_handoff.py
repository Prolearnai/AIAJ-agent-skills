"""Read one JSON task from stdin; return approved skill context from a pinned clean checkout."""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

if __package__:
    from .activate import route, require
else:
    from activate import route, require


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], check=True,
                          capture_output=True, text=True, timeout=15).stdout.strip()


def verify_checkout(root, expected):
    require(isinstance(expected, str) and re.fullmatch(r"[0-9a-f]{40}", expected), "Full trusted commit SHA required")
    require(Path(git(root, "rev-parse", "--show-toplevel")).resolve() == root.resolve(), "Not repository root")
    require(git(root, "rev-parse", "HEAD") == expected, "Checkout commit does not match pin")
    require(not git(root, "status", "--porcelain", "--untracked-files=all"), "Checkout must be clean")


def handoff(root, expected, host, profile, request):
    require(isinstance(request, dict) and set(request) == {"task"}, "Request must contain only task")
    verify_checkout(root, expected)
    result = route(root, request["task"], profile=profile, host=host)
    verify_checkout(root, expected)
    return {**result, "source_commit": expected, "schema_version": 1}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", required=True, type=Path)
    p.add_argument("--commit", required=True)
    p.add_argument("--host", required=True)
    p.add_argument("--profile", required=True)
    args = p.parse_args()
    try:
        raw = sys.stdin.read(100001)
        require(len(raw) <= 100000, "Request too large")
        result = handoff(args.root, args.commit, args.host, args.profile, json.loads(raw))
        print(json.dumps(result, ensure_ascii=True))
        return 0 if result["status"] == "ready" else 2
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(json.dumps({"status": "blocked", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
