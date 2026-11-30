---
name: skill-improvement
description: Improve agent procedures using reproducible evaluation and versioned changes.
---

# skill-improvement

## Workflow
Define a baseline and representative success/failure fixtures. Capture sanitized execution evidence. Identify the root cause and make the smallest change. Test against baseline and negative cases; compare outcomes and cost. Submit changes for review; retain rollback revision. Never rewrite instructions to evade restrictions.

## Output
A change proposal, before/after results, regression cases and rollback reference.

## Acceptance checks
- Confirm the task scope and available tools.
- Record evidence for each material claim and action.
- Distinguish verified success from unverified or blocked work.
- Do not expose secrets or override user authorization.

Status: candidate; evaluate against task-specific fixtures before production use.
