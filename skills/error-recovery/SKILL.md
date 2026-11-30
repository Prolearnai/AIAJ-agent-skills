---
name: error-recovery
description: Diagnose failures and implement durable recovery controls.
---

# error-recovery

## Workflow
Capture exact errors and context; distinguish symptoms from root causes. Check dependency health and permissions. Reproduce safely; implement minimal fix and bounded retry with idempotency. Validate negative cases and rollback. Report remaining blockers rather than claiming success.

## Output
A root-cause report, verified fix or escalation, and prevention controls.

## Acceptance checks
- Confirm the task scope and available tools.
- Record evidence for each material claim and action.
- Distinguish verified success from unverified or blocked work.
- Do not expose secrets or override user authorization.

Status: candidate; evaluate against task-specific fixtures before production use.
