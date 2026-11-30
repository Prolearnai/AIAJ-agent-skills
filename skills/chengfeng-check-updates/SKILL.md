---
name: chengfeng-check-updates
description: Check native video editing plugin and Runtime identity, compatibility, service readiness and safe update boundaries.
---

# chengfeng-check-updates

## Workflow
Identify the actual installed host, source, pinned plugin revision, checksums and Runtime version. Use documented read-only readiness checks and distinguish ready, new-session-needed and blocked. Plugin installation, Runtime preparation, tool discovery and real editing are separate acceptance gates. Use vetted exact releases and explicit approval for installation or updates; avoid replacing unknown installations, downgrades, killing unrelated processes, starting duplicate services or silently changing ports. The reviewed prerelease pairs plugin 0.10.11 and bootstrap 0.5.3 with public Runtime 0.4.11, while its new workbench needs >=0.5.9. Treat this as a documented snapshot, not verified current local state.

## Output
An editable artifact or documented operational result, with source identity, revision, evidence, limitations and next required action.

## Acceptance checks
- Verify input provenance, permissions and actual tool capabilities; preserve original assets.
- Independently read back the requested result and distinguish proposal, execution and verification.
- Report missing runtime or incompatible versions rather than simulating native success.

Status: candidate; documentation reviewed, runtime not tested.

Source: https://github.com/Agentchengfeng/chengfeng-videocut-skills/blob/a33b43e08c34fa8beeb5e78498e852f4e80975a5/plugins/chengfeng-videocut/skills/chengfeng-check-updates/SKILL.md
Attribution: chengfeng / AI产品自由 (2026). Original AIAJ summary; see ../../docs/chengfeng-integration.md.
