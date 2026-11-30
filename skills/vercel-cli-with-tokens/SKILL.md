---
name: vercel-cli-with-tokens
description: Manage Vercel through authorized token-based CLI workflows without exposing credentials.
---

# vercel-cli-with-tokens

## Workflow
Use existing connector or secret store before local CLI. Verify token presence without printing value; scope credentials to intended team/project and confirm flags from installed help. Never search unrelated files for tokens or leak secrets into command output. Verify target environment before env/domain/deployment changes; no billing or plan changes without separate authorization. Read back effective state.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Original AIAJ operational summary; upstream README declares MIT (README declaration). No upstream scripts or verbatim skill text included.
Source: https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/vercel-cli-with-tokens/SKILL.md
