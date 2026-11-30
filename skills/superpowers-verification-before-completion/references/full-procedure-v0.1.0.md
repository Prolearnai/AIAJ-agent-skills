---
name: superpowers-verification-before-completion
description: Require fresh, direct acceptance evidence before reporting work completed, fixed, deployed or passing.
---

# superpowers-verification-before-completion

## Workflow
List material acceptance claims and identify an independent observable check for each. Run the current appropriate command, query or readback and inspect full relevant output, exit status, artifact identity and freshness. A successful write or HTTP response is not proof of downstream success; distinguish commit, CI, deployment, delivery and user-visible behavior. Report tests not run, partial failures and inaccessible evidence. Reconcile unknown side effects rather than blindly retrying. Never infer success from silence, another agent's assertion or a previous run.

## Output
An evidence-backed result, relevant artifact or task ledger, with actual verification, limitations and unresolved issues.

## Acceptance checks
- Every completion claim has matching current evidence or is explicitly blocked/unverified.
- Respect scope, permissions and current runtime capabilities.
- Report completed, blocked and unverified outcomes separately.

Status: candidate; source reviewed, behavioral evaluation pending.

Original AIAJ adaptation of [Superpowers verification-before-completion](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md). Copyright (c) 2025 Jesse Vincent. MIT; see [license](../../docs/licenses/superpowers-MIT.txt).
