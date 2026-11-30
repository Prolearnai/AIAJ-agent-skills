---
name: superpowers-finishing-a-development-branch
description: Verify completed development work and safely integrate, retain or discard its branch with authorization.
---

# superpowers-finishing-a-development-branch

## Workflow
Run relevant tests and project suite, inspect diff and current branch/base identity. Choose integration action within the user's authorization and repository policy; default to reviewable branch/PR for risky changes. Merge or deploy only when permitted, then verify resulting state and required checks. Preserve unmerged changes and user work. Remove worktrees or branches only when authorized and safe; do not force delete or discard unrelated work.

## Output
An evidence-backed result, relevant artifact or task ledger, with actual verification, limitations and unresolved issues.

## Acceptance checks
- Correct branch and final commit verified; integration and cleanup reported separately; no data loss.
- Respect scope, permissions and current runtime capabilities.
- Report completed, blocked and unverified outcomes separately.

Status: candidate; source reviewed, behavioral evaluation pending.

Original AIAJ adaptation of [Superpowers finishing-a-development-branch](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/finishing-a-development-branch/SKILL.md). Copyright (c) 2025 Jesse Vincent. MIT; see [license](../../docs/licenses/superpowers-MIT.txt).
