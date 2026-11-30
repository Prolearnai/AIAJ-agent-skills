---
name: tob-devcontainer-setup
description: Configure isolated reproducible development containers with safe credential and filesystem boundaries.
---

# tob-devcontainer-setup

## Workflow
Inspect project languages, existing Docker setup and host support. Pin trusted images and dependencies; use least-privilege users, scoped mounts and secret injection, avoid host socket and broad permissions unless explicitly required. Test build, startup, dependencies and project suite, preserve user data and document teardown.

## Output
A traceable artifact or execution report with actual results, evidence, scope and limitations.

## Acceptance checks
- Verify authorization, tool availability, version and environment before execution.
- Test the actual requested behavior and record reproducible evidence, including failures.
- Preserve user assets, protect secrets and distinguish completed from unverified work.

Status: candidate; behavioral evaluation pending.

Adaptation of Trail of Bits material, licensed CC BY-SA 4.0; changes: original AIAJ summary, restricted scope and host-independent verification. This adapted skill is released under CC BY-SA 4.0; see ../../docs/licenses/trailofbits-CC-BY-SA-4.0.txt.
Source: https://github.com/trailofbits/skills/blob/149d7b21f4067765b82e67029730b42d228ef4b4/plugins/devcontainer-setup/skills/devcontainer-setup/SKILL.md
