---
name: apify-actor-development
description: Build and test Apify Actors with explicit input and output schemas.
---

# apify-actor-development

## Workflow
Verify target SDK/runtime and current API docs. Define bounded JSON inputs, dataset outputs, error behavior and secret handling; implement containerized task with validated schemas and observability. Test local or sandbox with synthetic data and limits. Deploy only under authorized account and budget, verify build/run IDs and dataset contents.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Original AIAJ operational summary; upstream README declares Apache-2.0 (README declaration). No upstream scripts or verbatim skill text included.
Source: https://github.com/apify/agent-skills/blob/fe2cbcc3338e0546fb03c7057799f29cae6a78ef/skills/apify-actor-development/SKILL.md
