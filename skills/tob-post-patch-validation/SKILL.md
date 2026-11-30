---
name: tob-post-patch-validation
description: Validate defensive security fixes with baseline-versus-patched regression evidence.
---

# tob-post-patch-validation

## Workflow
Use an authorized isolated fixture reproducing reported failure without affecting third parties. Compare baseline and patched results, check related input classes, legitimate behavior and new regressions. Record exact revisions, commands and test outputs. Distinguish fixed case from unresolved root-cause variants; no production exploitation.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Adaptation of Trail of Bits material, licensed CC BY-SA 4.0; changes: original AIAJ summary, restricted scope and host-independent verification. This adapted skill is released under CC BY-SA 4.0; see ../../docs/licenses/trailofbits-CC-BY-SA-4.0.txt.
Source: https://github.com/trailofbits/skills/blob/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/post-patch-validation/skills/post-patch-validation/SKILL.md
