---
name: tob-differential-review
description: Review code changes for security regressions and affected call paths.
---

# tob-differential-review

## Workflow
Verify exact base/head and intended diff. Prioritize changed authentication, authorization, data validation, secrets and external effects. Trace affected callers and tests; compare old/new behavior and identify evidence-backed regressions. Report severity and uncertainty, validate fixes in authorized test environment.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Adaptation of Trail of Bits material, licensed CC BY-SA 4.0; changes: original AIAJ summary, restricted scope and host-independent verification. This adapted skill is released under CC BY-SA 4.0; see ../../docs/licenses/trailofbits-CC-BY-SA-4.0.txt.
Source: https://github.com/trailofbits/skills/blob/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/differential-review/skills/differential-review/SKILL.md
