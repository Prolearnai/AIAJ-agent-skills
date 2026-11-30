---
name: superpowers-systematic-debugging
description: Find reproducible root causes through evidence, comparison and controlled experiments before fixing defects.
---

# superpowers-systematic-debugging

## Workflow
Capture exact error, environment, recent changes and a minimal reproducible failure. Trace the relevant data flow and dependency boundaries with sanitized diagnostics; compare working and failing cases. State one falsifiable hypothesis and test one variable at a time. Implement the smallest durable fix for the demonstrated cause and add regression tests. Run relevant and broader checks. If repeated attempts fail, reconsider architecture or escalate with evidence; do not bypass permissions or disable controls to hide failure.

## Output
An evidence-backed result, relevant artifact or task ledger, with actual verification, limitations and unresolved issues.

## Acceptance checks
- Reproduction, cause, fix and regression evidence form a traceable chain; uncertainty is explicit.
- Respect scope, permissions and current runtime capabilities.
- Report completed, blocked and unverified outcomes separately.

Status: candidate; source reviewed, behavioral evaluation pending.

Original AIAJ adaptation of [Superpowers systematic-debugging](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md). Copyright (c) 2025 Jesse Vincent. MIT; see [license](../../docs/licenses/superpowers-MIT.txt).
