---
name: tob-spec-to-code-compliance
description: Compare implementation behavior against explicit documented requirements.
---

# tob-spec-to-code-compliance

## Workflow
Extract testable requirements and link each to exact code or test evidence. Classify satisfied, contradicted, missing, unclear and undocumented behavior. Do not assume which artifact is authoritative when they conflict; report decision needed, add verification tests for approved changes.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Adaptation of Trail of Bits material, licensed CC BY-SA 4.0; changes: original AIAJ summary, restricted scope and host-independent verification. This adapted skill is released under CC BY-SA 4.0; see ../../docs/licenses/trailofbits-CC-BY-SA-4.0.txt.
Source: https://github.com/trailofbits/skills/blob/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/spec-to-code-compliance/skills/spec-to-code-compliance/SKILL.md
