---
name: superpowers-dispatching-parallel-agents
description: Delegate independent tasks to isolated workers and reconcile outputs without conflicting writes.
---

# superpowers-dispatching-parallel-agents

## Workflow
Partition work by root-cause or independent deliverable; identify dependencies and shared mutable resources. Give each worker bounded objective, inputs, allowed tools, ownership and output schema. Parallelize only independent work; serialize overlapping mutations. If actual worker tools are unavailable, perform sequentially and label it accurately. Integrate results, resolve conflicts and run cross-component verification.

## Output
An evidence-backed result, relevant artifact or task ledger, with actual verification, limitations and unresolved issues.

## Acceptance checks
- No shared-write conflicts, duplicate side effects or unsupported claims of independent review.
- Respect scope, permissions and current runtime capabilities.
- Report completed, blocked and unverified outcomes separately.

Status: candidate; source reviewed, behavioral evaluation pending.

Original AIAJ adaptation of [Superpowers dispatching-parallel-agents](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/dispatching-parallel-agents/SKILL.md). Copyright (c) 2025 Jesse Vincent. MIT; see [license](../../docs/licenses/superpowers-MIT.txt).
