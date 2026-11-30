"""Read-only readiness check using the actual pinned production handoff."""
import argparse
import json
from pathlib import Path
if __package__:
    from .activate import ROOT
    from .agent_handoff import handoff
else:
    from activate import ROOT
    from agent_handoff import handoff

TARGETS = {"outreach": "Verify business prospects and receipts",
           "grants": "Verify grant eligibility and receipts",
           "gateway": "Verify free model routing",
           "forex": "Verify forward performance evidence",
           "media": "Verify rendered video and publication"}


def preflight(root, commit):
    rows = []
    for profile, task in TARGETS.items():
        r = handoff(root, commit, "generic", profile, {"task": task})
        rows.append({"profile": profile, "status": r["status"], "approved": [x["name"] for x in r["selected"]],
                     "blocked": r["blocked"], "source_commit": r["source_commit"], "live_host_connected": False})
    return rows


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--root", type=Path, default=ROOT)
    p.add_argument("--commit", required=True)
    args = p.parse_args()
    print("PROJECT_PREFLIGHT " + json.dumps(preflight(args.root, args.commit)), flush=True)
