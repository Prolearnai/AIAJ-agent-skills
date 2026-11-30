"""Prepare hash-bound evaluation evidence for human review. Never approve or update catalog."""
import argparse
import json
import re
import sys
from pathlib import Path
if __package__:
    from .activate import ROOT, digest, encoded, load, require, resolve, score
    from .structured_eval import MODEL, REVISION, summarize
else:
    from activate import ROOT, digest, encoded, load, require, resolve, score
    from structured_eval import MODEL, REVISION, summarize

def stage(root, report, expected_commit, expected_run):
    name = report["skill"]
    require(re.fullmatch(r"[0-9a-f]{40}",expected_commit) is not None,"Exact evaluation commit required")
    require(re.fullmatch(r"[0-9]+",expected_run) is not None,"GitHub run ID required")
    provenance=report["provenance"]
    require(provenance["model"]==MODEL and provenance["revision"]==REVISION and
            provenance["commit"]==expected_commit and provenance["run_id"]==expected_run and
            provenance["paid_api_calls"]==0 and provenance["method"]=="greedy generated JSON","Unexpected provenance")
    cases=load(root/"evaluations"/"structured-v1.json")["skills"][name]
    require(report["fixture_sha256"]==digest(encoded(cases)),"Fixture mismatch")
    result=summarize(root,name,cases,report["records"],report["skill_sha256"])
    require(result==report["result"],"Report result mismatch")
    require(result["eligible_for_review"],"Not eligible for review")
    fixture={"schema_version":1,"suite":"structured-v1","cases":[
        {"id":c["id"],"kind":c["kind"],"checks":{"format":True,"action":True,"status":True}} for c in cases]}
    observations={"skill_sha256":report["skill_sha256"],"fixture_sha256":digest(encoded(fixture)),"cases":{}}
    for record in report["records"]:
        observations["cases"].setdefault(record["id"],{})[record["arm"]]={
            "checks":record["checks"],"evidence":"sha256:"+digest(encoded(record))}
    gate=score(fixture,observations,report["skill_sha256"])
    require(gate["eligible_for_review"],"Legacy scoring gate failed")
    return {"fixture.json":fixture,"observations.json":observations,"raw-report.json":report,
            "review-request.json":{"skill":name,"skill_sha256":report["skill_sha256"],"result":gate,
                "report_sha256":digest(encoded(report)),"run_id":expected_run,"commit":expected_commit,
                "decision":"pending-independent-review",
                "requirements":["Authenticate actual GitHub run and raw records independently",
                "Review licensing and provenance","Require broader production-relevant evaluation",
                "Verify actual host canary and rollback","Record a genuine independent reviewer and reference"],
                "note":"Generated request is not review.json and cannot approve a skill."}}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("report",type=Path)
    p.add_argument("--commit",required=True)
    p.add_argument("--run",required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--root",type=Path,default=ROOT)
    a=p.parse_args()
    try:
        package=stage(a.root,load(a.report),a.commit,a.run)
        a.output.mkdir(parents=True,exist_ok=False)
        for name,data in package.items():
            (a.output/name).write_bytes(encoded(data))
        print(json.dumps({"status":"pending-independent-review","output":str(a.output)}))
        return 0
    except (ValueError,KeyError,TypeError,OSError) as exc:
        print(json.dumps({"status":"blocked","error":str(exc)}),file=sys.stderr)
        return 1

if __name__=="__main__":
    sys.exit(main())
