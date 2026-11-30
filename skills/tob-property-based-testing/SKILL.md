---
name: tob-property-based-testing
description: Design property-based tests for invariants across representative input domains.
---

# tob-property-based-testing

## Workflow
Choose meaningful invariants such as round-trip consistency, idempotency, ordering and tenant isolation. Use supported generators with valid and invalid boundaries; avoid tautological assertions. Reproduce and minimize failing cases, verify actual defects and add stable regression tests. Record seeds and coverage limitations.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Adaptation of Trail of Bits material, licensed CC BY-SA 4.0; changes: original AIAJ summary, restricted scope and host-independent verification. This adapted skill is released under CC BY-SA 4.0; see ../../docs/licenses/trailofbits-CC-BY-SA-4.0.txt.
Source: https://github.com/trailofbits/skills/blob/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/property-based-testing/skills/property-based-testing/SKILL.md
