---
name: task-execution
description: Execute authorized multi-step tasks and verify their outcomes.
---

# task-execution

## Workflow
Translate the request into acceptance criteria. Identify dependencies, permissions and side effects. Use least-privilege tools. Check actual results at each consequential step; retry only when idempotent. Stop at genuine blockers and preserve partial work. Reconcile final outcomes against criteria.

## Output
An evidence-backed completion report separating completed, attempted, blocked and unverified work.

## Acceptance checks
- Confirm the task scope and available tools.
- Record evidence for each material claim and action.
- Distinguish verified success from unverified or blocked work.
- Do not expose secrets or override user authorization.

Status: candidate; evaluate against task-specific fixtures before production use.
