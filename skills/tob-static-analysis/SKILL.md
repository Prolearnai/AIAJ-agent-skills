---
name: tob-static-analysis
description: Run authorized static security analysis and reconcile scanner findings.
---

# tob-static-analysis

## Workflow
Identify supported languages and repository scope; verify available Semgrep or CodeQL licensing, rules and versions before running. Use isolated authorized source scans without transmitting private code to unapproved services. Preserve SARIF or equivalent tool output; deduplicate, inspect file/line evidence and validate false positives. Report scan coverage and errors, not guarantees of absence of vulnerabilities.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Adaptation of Trail of Bits material, licensed CC BY-SA 4.0; changes: original AIAJ summary, restricted scope and host-independent verification. This adapted skill is released under CC BY-SA 4.0; see ../../docs/licenses/trailofbits-CC-BY-SA-4.0.txt.
Source: https://github.com/trailofbits/skills/blob/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/static-analysis/skills/semgrep/SKILL.md
