---
name: superpowers-using-git-worktrees
description: Isolate engineering changes in an existing or newly authorized Git worktree or equivalent branch.
---

# superpowers-using-git-worktrees

## Workflow
Inspect repo status, branch and existing isolation first; preserve dirty user changes. Prefer the host's native worktree mechanism, otherwise use Git only if installed and authorized. Choose a nonconflicting path and safe branch from a verified base, check ignore rules and dependency setup. Establish baseline test results before edits. If operating through a GitHub connector with no local checkout, use an appropriate branch and disclose that it is not a local worktree. Never overwrite or delete user files to force isolation.

## Output
An evidence-backed result, relevant artifact or task ledger, with actual verification, limitations and unresolved issues.

## Acceptance checks
- Workspace and base identity verified; baseline failures and isolation limitations recorded.
- Respect scope, permissions and current runtime capabilities.
- Report completed, blocked and unverified outcomes separately.

Status: candidate; source reviewed, behavioral evaluation pending.

Original AIAJ adaptation of [Superpowers using-git-worktrees](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/using-git-worktrees/SKILL.md). Copyright (c) 2025 Jesse Vincent. MIT; see [license](../../docs/licenses/superpowers-MIT.txt).
