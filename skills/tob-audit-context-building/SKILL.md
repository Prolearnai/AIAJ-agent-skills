---
name: tob-audit-context-building
description: Map authorized codebase architecture and trust boundaries before security review.
---

# tob-audit-context-building

## Workflow
Identify scope, entry points, data flow, assumptions, dependencies and privileged operations from actual code. Record file/line evidence and unknowns, distinguish architectural facts from findings. Establish threat model and pass verified context to subsequent review without speculative vulnerabilities.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Adaptation of Trail of Bits material, licensed CC BY-SA 4.0; changes: original AIAJ summary, restricted scope and host-independent verification. This adapted skill is released under CC BY-SA 4.0; see ../../docs/licenses/trailofbits-CC-BY-SA-4.0.txt.
Source: https://github.com/trailofbits/skills/blob/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/audit-context-building/skills/audit-context-building/SKILL.md
