---
name: superpowers-requesting-code-review
description: Review exact code changes against requirements, failure modes and implementation quality.
---

# superpowers-requesting-code-review

## Workflow
Capture immutable base and head identifiers; verify a nonempty intended diff and use the merge base for diverged branches. Supply reviewer the spec, changed paths, test evidence, known limitations and risk areas without unrelated secrets. Use a genuinely independent reviewer only if available; otherwise label review as self-review. Grade issues by severity, fix material defects before integration, rerun tests and record accepted residual risk.

## Output
An evidence-backed result, relevant artifact or task ledger, with actual verification, limitations and unresolved issues.

## Acceptance checks
- Review refers to the actual change and distinguishes verified defects from hypotheses.
- Respect scope, permissions and current runtime capabilities.
- Report completed, blocked and unverified outcomes separately.

Status: candidate; source reviewed, behavioral evaluation pending.

Original AIAJ adaptation of [Superpowers requesting-code-review](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/requesting-code-review/SKILL.md). Copyright (c) 2025 Jesse Vincent. MIT; see [license](../../docs/licenses/superpowers-MIT.txt).
