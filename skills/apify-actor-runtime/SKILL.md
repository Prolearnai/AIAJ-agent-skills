---
name: apify-actor-runtime
description: Evaluate Apify Actors using a local container runtime before cloud deployment.
---

# apify-actor-runtime

## Workflow
Check actual Docker/Podman and CLI versions and experimental local runtime support. Review pinned installation steps and version-matched docs; isolate local state and confirm target endpoint is local before push/call. Do not assume offline operation for external websites. Verify container health, sample execution and output, then restore environment and report limitations.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Original AIAJ operational summary; upstream README declares Apache-2.0 (README declaration). No upstream scripts or verbatim skill text included.
Source: https://github.com/apify/agent-skills/blob/fe2cbcc3338e0546fb03c7057799f29cae6a78ef/skills/apify-actor-runtime/SKILL.md
