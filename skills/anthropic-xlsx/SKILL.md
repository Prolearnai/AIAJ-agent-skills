---
name: anthropic-xlsx
description: Create and repair spreadsheets with formula integrity, data validation and reconciled totals.
---

# anthropic-xlsx

## Workflow
Use the host's spreadsheet tools and preserve existing formulas, references, styles and sheets. Distinguish inputs from calculations; use correct formats and formulas, avoid hardcoded derived values. Recalculate using supported engine, inspect errors, validate sample calculations and reconcile totals; if formulas cannot be recalculated, label cached results unverified. Do not alter existing source data without scope.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Original AIAJ adaptation of Anthropic skill; Apache-2.0; see per-source license copies in ../../docs/licenses/.
Source: https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/xlsx/SKILL.md
