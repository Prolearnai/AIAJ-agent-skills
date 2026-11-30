---
name: tob-agentic-actions-auditor
description: Audit authorized AI-enabled CI workflows for untrusted inputs and excessive permissions.
---

# tob-agentic-actions-auditor

## Workflow
Map workflow triggers, trust boundaries, actor identity, token scopes and inputs reaching agents. Inspect prompt handling, execution sandbox and write permissions for unsafe defaults. Use static evidence and synthetic fixtures only; recommend least privilege and separation of untrusted data from instructions. Document affected lines, impact, remediation and retest evidence.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Adaptation of Trail of Bits material, licensed CC BY-SA 4.0; changes: original AIAJ summary, restricted scope and host-independent verification. This adapted skill is released under CC BY-SA 4.0; see ../../docs/licenses/trailofbits-CC-BY-SA-4.0.txt.
Source: https://github.com/trailofbits/skills/blob/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/agentic-actions-auditor/skills/agentic-actions-auditor/SKILL.md
