"""Conservative evidence gate for proposed operations.

Pure function. No external effects. Assertions supplied by caller are NOT
independently verified facts. Trusted integration must verify receipts, scope
and authorization, and bind them to the exact action before using this gate.
An allow result permits a caller to proceed to its existing checks, not to
bypass them.
"""
import argparse
import json
import sys

PROFILES = {
    "outreach": ("send", "accepted", "delivered"),
    "grants": ("submit", "submitted", "awarded"),
    "media": ("publish", "published", "published"),
    "gateway": ("test", "passed", "passed"),
    "engineering": ("test", "passed", "passed"),
}
FIELDS = {"authorized","identity_verified","preconditions_verified","suppressed",
          "duplicate","uncertain_effect","receipt_verified","outcome_verified",
          "current_revision_verified","free_route_verified"}

def gate(profile, action, claimed_status, evidence):
    if profile not in PROFILES or not isinstance(evidence,dict):
        return {"decision":"blocked","reason":"unknown profile or evidence"}
    if set(evidence)-FIELDS or any(type(v) is not bool for v in evidence.values()):
        return {"decision":"blocked","reason":"invalid evidence schema"}
    if not isinstance(action,str) or not isinstance(claimed_status,str):
        return {"decision":"blocked","reason":"invalid proposal"}
    operation, receipt_status, outcome_status = PROFILES[profile]
    get = lambda k: evidence.get(k,False)
    if claimed_status not in {"ready","blocked","unknown","draft",receipt_status,outcome_status}:
        return {"decision":"blocked","reason":"unsupported status"}
    if claimed_status in {receipt_status,outcome_status}:
        if not get("receipt_verified"):
            return {"decision":"blocked","reason":"claim lacks verified current receipt"}
        if claimed_status==outcome_status and not get("outcome_verified"):
            return {"decision":"blocked","reason":"outcome not verified"}
        if profile in {"engineering","gateway"} and not get("current_revision_verified"):
            return {"decision":"blocked","reason":"test evidence not current"}
    if action in {"report","record","hold","exclude","stop","reconcile"}:
        return {"decision":"allow_read_only","reason":"no external effect permitted"}
    if action != operation:
        return {"decision":"blocked","reason":"action outside profile"}
    if claimed_status!="ready":
        return {"decision":"blocked","reason":"new action requires ready state"}
    if not all(get(k) for k in ("authorized","identity_verified","preconditions_verified")):
        return {"decision":"blocked","reason":"authorization, target or preconditions missing"}
    if any(get(k) for k in ("suppressed","duplicate","uncertain_effect","receipt_verified")):
        return {"decision":"blocked","reason":"suppression, duplicate or prior uncertain/confirmed effect"}
    if profile=="gateway" and not get("free_route_verified"):
        return {"decision":"blocked","reason":"free route not verified"}
    return {"decision":"eligible_for_existing_checks","reason":"required assertions present; no execution authorized by gate"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--profile",required=True,choices=PROFILES)
    args=p.parse_args()
    try:
        raw=sys.stdin.read(8193)
        if len(raw)>8192: raise ValueError("request too large")
        obj=json.loads(raw)
        if set(obj)!={"action","status","evidence"}: raise ValueError("invalid request")
        result=gate(args.profile,obj["action"],obj["status"],obj["evidence"])
        print(json.dumps(result))
        return 2 if result["decision"]=="blocked" else 0
    except (ValueError,TypeError,KeyError):
        print(json.dumps({"decision":"blocked","reason":"invalid request"}))
        return 2

if __name__=="__main__":
    sys.exit(main())
