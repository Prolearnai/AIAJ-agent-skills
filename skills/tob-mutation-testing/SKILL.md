---
name: tob-mutation-testing
description: Evaluate test strength through controlled mutation testing in isolated code.
---

# tob-mutation-testing

## Workflow
Select a supported mutation tool and bounded target; establish passing baseline and exclude production deployment. Run mutations in isolated workspace, inspect surviving, killed, equivalent and invalid mutants. Improve meaningful tests, rerun and report measured results and coverage rather than claiming exhaustive correctness.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Adaptation of Trail of Bits material, licensed CC BY-SA 4.0; changes: original AIAJ summary, restricted scope and host-independent verification. This adapted skill is released under CC BY-SA 4.0; see ../../docs/licenses/trailofbits-CC-BY-SA-4.0.txt.
Source: https://github.com/trailofbits/skills/blob/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/mutation-testing/skills/mutation-testing/SKILL.md
