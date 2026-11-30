---
name: apify-actorization
description: Wrap authorized existing programs as reusable Apify Actors without breaking their original behavior.
---

# apify-actorization

## Workflow
Inspect program entry points, dependencies, input/output and exit codes. Define Actor-compatible container and schemas using supported SDK or CLI adapter, keep credentials outside images, preserve standalone behavior. Test equivalence with existing program and failure handling locally; deploy only if authorized.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Original AIAJ operational summary; upstream README declares Apache-2.0 (README declaration). No upstream scripts or verbatim skill text included.
Source: https://github.com/apify/agent-skills/blob/fe2cbcc3338e0546fb03c7057799f29cae6a78ef/skills/apify-actorization/SKILL.md
