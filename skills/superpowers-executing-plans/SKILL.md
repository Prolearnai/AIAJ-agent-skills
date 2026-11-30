---
name: superpowers-executing-plans
description: Execute a reviewed implementation plan inline with a task ledger, test evidence and final review.
---

# superpowers-executing-plans

## Workflow
Read the agreed plan, inspect current state and establish an isolated baseline where feasible. Execute tasks in dependency order; record planned, running, verified, blocked and failed states. Apply TDD to behavior changes. Preserve actual test output, commands and exit codes; never mark a task complete merely because code was written. Continue within authorized scope and budget; reconcile uncertain external writes before retrying. Perform a fresh whole-change review when available, otherwise disclose self-review. Finish only after final acceptance checks.

## Output
An evidence-backed result, relevant artifact or task ledger, with actual verification, limitations and unresolved issues.

## Acceptance checks
- Each completed task has direct evidence; incomplete tasks remain visible and final suite results are reported.
- Respect scope, permissions and current runtime capabilities.
- Report completed, blocked and unverified outcomes separately.

Status: candidate; source reviewed, behavioral evaluation pending.

Original AIAJ adaptation of [Superpowers executing-plans](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/executing-plans/SKILL.md). Copyright (c) 2025 Jesse Vincent. MIT; see [license](../../docs/licenses/superpowers-MIT.txt).
