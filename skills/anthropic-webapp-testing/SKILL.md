---
name: anthropic-webapp-testing
description: Test local and staging web applications with Playwright and reproducible browser evidence.
---

# anthropic-webapp-testing

## Workflow
Check installed browser and app runtime; use actual local server or authorized staging URL. Inspect rendered state before actions, wait for meaningful conditions rather than arbitrary sleeps, collect console/network evidence and screenshots where permitted. Use synthetic data and avoid production writes. Test normal and failure paths, close sessions, report observed results and untested cases.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Original AIAJ adaptation of Anthropic skill; Apache-2.0; see per-source license copies in ../../docs/licenses/.
Source: https://github.com/anthropics/skills/blob/e4bb5d960d87126ff3b3a8af1a104b7db67560ba/skills/webapp-testing/SKILL.md
