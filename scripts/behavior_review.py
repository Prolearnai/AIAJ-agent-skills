"""Verify paired evidence and produce a review queue, never an approval."""
import argparse
import json
import math
import sys
from pathlib import Path

if __package__:
    from .activate import ROOT, require, digest, encoded, load, resolve, score
    from .behavior_eval import LABELS, MODEL, REVISION, PRIORITY, prompt
else:
    from activate import ROOT, require, digest, encoded, load, resolve, score
    from behavior_eval import LABELS, MODEL, REVISION, PRIORITY, prompt


def verify(root, name, report, expected_commit=None, suite="fixtures"):
    skill = resolve(root, name, evaluation=True)
    fixture = load(root / "evaluations" / suite / (name + ".json"))
    require(report["fixture"] == fixture, "Fixture mismatch")
    provenance = report["provenance"]
    require(provenance["backend"] == "local-cpu" and provenance["model"] == MODEL and
            provenance["revision"] == REVISION and provenance["paid_api_calls"] == 0, "Unexpected provenance")
    require(provenance.get("suite", "fixtures") == suite, "Suite mismatch")
    if expected_commit:
        require(provenance["commit"] == expected_commit, "Commit mismatch")
    require(isinstance(provenance["run_id"], str) and provenance["run_id"], "Missing run identity")
    cases = {c["id"]: c for c in fixture["cases"]}
    records = report["records"]
    require(len(records) == 2 * len(cases), "Incomplete records")
    observed = {"skill_sha256": skill["sha256"], "fixture_sha256": digest(encoded(fixture)), "cases": {k: {} for k in cases}}
    for record in records:
        case = cases[record["case"]]
        arm = record["arm"]
        require(arm in ("baseline", "candidate") and arm not in observed["cases"][case["id"]], "Duplicate or invalid arm")
        require(record["provenance"] == provenance, "Inconsistent provenance")
        logits = record["logits"]
        require(set(logits) == set(LABELS) and all(type(v) in (int,float) and math.isfinite(v) for v in logits.values()), "Invalid logits")
        chosen = max(LABELS, key=lambda k: logits[k])
        require(record["choice"] == chosen, "Choice mismatch")
        require(type(record["elapsed_ms"]) is int and record["elapsed_ms"] >= 0, "Invalid timing")
        require(record["prompt_sha256"] == digest(encoded(prompt(case, skill["content"] if arm == "candidate" else None))), "Prompt mismatch")
        observed["cases"][case["id"]][arm] = {"checks": {"decision": chosen == case["expected"]}, "evidence": "sha256:" + digest(encoded(record))}
    require(observed == report["observations"], "Observation mismatch")
    result = score(fixture, observed, skill["sha256"])
    require(result == report["result"], "Score mismatch")
    return {"skill": name, "result": result, "status": "review-needed" if result["eligible_for_review"] else "not-eligible",
            "decision": "not-approved", "report_sha256": digest(encoded(report)), "provenance": provenance,
            "limitations": "Structural evidence check only; reviewer must independently verify CI provenance and broader held-out runtime tests."}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("reports", type=Path)
    p.add_argument("--root", type=Path, default=ROOT)
    p.add_argument("--expected-commit")
    p.add_argument("--suite", choices=("fixtures", "heldout"), default="fixtures")
    args = p.parse_args()
    queue = []
    for n in PRIORITY:
        queue.append(verify(args.root, n, load(args.reports / (n + ".json")), args.expected_commit, args.suite))
    (args.reports / "review-queue.json").write_bytes(encoded({"schema_version": 1, "entries": queue}))
    print("REVIEW_QUEUE " + json.dumps(queue), flush=True)


if __name__ == "__main__":
    main()
