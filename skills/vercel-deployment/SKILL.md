---
name: vercel-deployment
description: Deploy authorized applications to the correct Vercel project and verify resulting deployment.
---

# vercel-deployment

## Workflow
Identify team, project, repo, branch, environment and linked deployment integration. Prefer existing authorized Git or connector workflow. Default preview unless production specifically authorized; do not expose private source or use temporary public deployment without scope. Verify commit, deployment ID, build logs, readiness, target URL and application smoke test. Report rollback path and distinct production promotion status.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Original AIAJ operational summary; upstream README declares MIT (README declaration). No upstream scripts or verbatim skill text included.
Source: https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/deploy-to-vercel/SKILL.md
