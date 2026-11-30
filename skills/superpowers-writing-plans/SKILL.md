---
name: superpowers-writing-plans
description: Create executable implementation plans with exact decisions, dependency ordering and behavioral acceptance tests.
---

# superpowers-writing-plans

## Workflow
Translate agreed requirements into a proportionate plan. Identify exact files/interfaces where known, task boundaries, dependency order, constraints, test assertions, expected results and rollback. Include high-risk implied failure cases such as authorization, invalid input, partial writes and retries. Avoid speculative detail or unnecessary features. Review plan against the spec and use existing authorization for agreed scope; seek decisions only for material unresolved choices. Record plan revision and execution method.

## Output
An evidence-backed result, relevant artifact or task ledger, with actual verification, limitations and unresolved issues.

## Acceptance checks
- Plan is actionable, covers acceptance and failure modes, and has no invented file or API assumptions.
- Respect scope, permissions and current runtime capabilities.
- Report completed, blocked and unverified outcomes separately.

Status: candidate; source reviewed, behavioral evaluation pending.

Original AIAJ adaptation of [Superpowers writing-plans](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md). Copyright (c) 2025 Jesse Vincent. MIT; see [license](../../docs/licenses/superpowers-MIT.txt).
