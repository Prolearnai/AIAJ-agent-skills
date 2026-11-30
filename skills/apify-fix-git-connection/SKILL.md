---
name: apify-fix-git-connection
description: Diagnose Apify Git-sourced Actor builds and webhook integration failures.
---

# apify-fix-git-connection

## Workflow
Check actual actor/project identity and branch. Separate repository clone/auth failure from push-trigger/webhook failure. Inspect existing logs, key permissions and integration state without exposing secrets. Make smallest authorized repair; verify one test push or supported trigger and successful build/run. Avoid rotating unrelated credentials.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Original AIAJ operational summary; upstream README declares Apache-2.0 (README declaration). No upstream scripts or verbatim skill text included.
Source: https://github.com/apify/agent-skills/blob/fe2cbcc3338e0546fb03c7057799f29cae6a78ef/skills/apify-fix-git-connection/SKILL.md
