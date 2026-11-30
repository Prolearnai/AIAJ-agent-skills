---
name: multi-agent-orchestration
description: Coordinate agents and tools across a shared workflow.
---

# multi-agent-orchestration

## Workflow
Define task contracts, roles, inputs and output schemas. Route to least-privilege agents; isolate secrets and untrusted content. Use durable state, idempotency keys and bounded retries. Validate outputs independently; prevent duplicate side effects and escalate conflicting instructions.

## Output
A task ledger with traceable handoffs, validation and completion evidence.

## Acceptance checks
- Confirm the task scope and available tools.
- Record evidence for each material claim and action.
- Distinguish verified success from unverified or blocked work.
- Do not expose secrets or override user authorization.

Status: candidate; evaluate against task-specific fixtures before production use.
