"""Discover public GitHub skill repositories; never execute or install candidates."""
import argparse
import datetime
import json
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.github.com"
QUERIES = ("topic:agent-skills archived:false", "agent-skills in:name archived:false")
LICENSES = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC"}
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
SHA = re.compile(r"[0-9a-f]{40}")

def api(path, params=None):
    if not path.startswith("/") or path.startswith("//"):
        raise ValueError("Invalid GitHub API path")
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "aiaj-skill-discovery"}
    if os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=20) as response:
        raw = response.read(8_000_001)
    if len(raw) > 8_000_000:
        raise ValueError("GitHub response too large")
    return json.loads(raw)

def inspect_repo(item, get=api):
    name = item["full_name"]
    if not REPO.fullmatch(name) or item.get("private") or item.get("archived"):
        return None
    license_id = (item.get("license") or {}).get("spdx_id")
    branch = urllib.parse.quote(item["default_branch"], safe="")
    commit = get(f"/repos/{name}/commits/{branch}")["sha"]
    if not SHA.fullmatch(commit):
        raise ValueError("Invalid commit")
    tree = get(f"/repos/{name}/git/trees/{commit}", {"recursive": 1})
    paths = sorted(x["path"] for x in tree["tree"]
                   if x.get("type") == "blob" and x.get("mode") == "100644"
                   and (x["path"] == "SKILL.md" or x["path"].endswith("/SKILL.md"))
                   and 0 < x.get("size", 0) <= 100_000)
    if not paths:
        return None
    return {"repository": name, "url": f"https://github.com/{name}",
            "commit": commit, "license": license_id, "stars": item.get("stargazers_count", 0),
            "updated_at": item.get("pushed_at"), "skill_paths": paths[:40],
            "tree_truncated": bool(tree.get("truncated")) or len(paths) > 40,
            "status": "quarantined", "license_screen": license_id in LICENSES,
            "required_review": ["license at skill level", "prompt injection and tool scope",
                                "dependencies and scripts", "behavior and regression evaluation"]}

def discover(limit, get=api):
    repos = {}
    errors = []
    for query in QUERIES:
        try:
            result = get("/search/repositories", {"q": query, "sort": "stars", "per_page": limit})
            for item in result["items"]:
                repos[item["full_name"]] = item
        except Exception as exc:
            errors.append({"query": query, "error_type": type(exc).__name__})
    candidates = []
    for item in sorted(repos.values(), key=lambda x: (-x.get("stargazers_count", 0), x["full_name"]))[:limit]:
        try:
            candidate = inspect_repo(item, get)
            if candidate:
                candidates.append(candidate)
        except Exception as exc:
            errors.append({"repository": item["full_name"], "error_type": type(exc).__name__})
    return {"schema_version": 1, "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "candidates": candidates, "errors": errors, "status": "partial" if errors else "complete"}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--output", type=Path, default=Path("reports/candidates.json"))
    args = parser.parse_args()
    if not 1 <= args.limit <= 25:
        parser.error("limit must be 1–25")
    report = discover(args.limit)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"{len(report['candidates'])} quarantined candidates; {len(report['errors'])} errors")
    if report["errors"]:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
