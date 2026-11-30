---
name: tob-open-sourcing
description: Assess repositories for safe public release, licensing and documentation readiness.
---

# tob-open-sourcing

## Workflow
Inspect repository and history for sensitive material, credentials, private data and third-party licenses without exposing secrets. Verify ownership and intended release scope, documentation, tests, dependencies and CI. Report blocking issues; do not publish or change visibility without authorization. Rotate exposed credentials through authorized mechanisms, and verify the release separately.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Adaptation of Trail of Bits material, licensed CC BY-SA 4.0; changes: original AIAJ summary, restricted scope and host-independent verification. This adapted skill is released under CC BY-SA 4.0; see ../../docs/licenses/trailofbits-CC-BY-SA-4.0.txt.
Source: https://github.com/trailofbits/skills/blob/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/open-sourcing/skills/open-sourcing/SKILL.md
