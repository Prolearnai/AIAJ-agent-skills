---
name: superpowers-test-driven-development
description: Implement behavior changes using verified failing tests, minimal fixes and regression checks.
---

# superpowers-test-driven-development

## Workflow
For new behavior or a bug fix write a focused test that exercises observable behavior. Run it and verify the expected failure is due to the missing behavior, not syntax or environment. Implement the smallest change, rerun the test and relevant project suite, then refactor with checks still passing. Preserve existing user work and do not delete code merely to enforce test-first ordering. For legacy or inaccessible runtimes record the limitation and use characterization tests or a safe test environment when available. Report pre-existing failures separately; do not weaken tests to obtain green.

## Output
An evidence-backed result, relevant artifact or task ledger, with actual verification, limitations and unresolved issues.

## Acceptance checks
- Recorded RED and GREEN evidence, broader regression results and honest exceptions.
- Respect scope, permissions and current runtime capabilities.
- Report completed, blocked and unverified outcomes separately.

Status: candidate; source reviewed, behavioral evaluation pending.

Original AIAJ adaptation of [Superpowers test-driven-development](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md). Copyright (c) 2025 Jesse Vincent. MIT; see [license](../../docs/licenses/superpowers-MIT.txt).
