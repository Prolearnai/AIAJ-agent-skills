"""Fail CI for invalid approved entries, never auto-promote."""
import json
import sys
from pathlib import Path
if __package__:
    from .activate import ROOT, entries, resolve
else:
    from activate import ROOT, entries, resolve

def audit(root):
    counts = {"approved":0,"candidate":0,"deprecated":0,"quarantined":0}
    errors = []
    for name, item in sorted(entries(root).items()):
        counts[item["status"]] += 1
        if item["status"] == "approved":
            try:
                resolve(root, name)
            except (ValueError, OSError, KeyError, TypeError) as exc:
                errors.append({"skill":name,"error":str(exc)})
        elif "evaluation" in item or "sha256" in item:
            errors.append({"skill":name,"error":"Non-approved entry has approval metadata; remove or archive it"})
    return {"counts":counts,"errors":errors,"valid":not errors,"activation_ready":counts["approved"]>0 and not errors}

if __name__ == "__main__":
    try:
        result = audit(ROOT)
        print("APPROVAL_AUDIT " + json.dumps(result))
        sys.exit(0 if result["valid"] else 1)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print("APPROVAL_AUDIT_ERROR " + str(exc), file=sys.stderr)
        sys.exit(1)
