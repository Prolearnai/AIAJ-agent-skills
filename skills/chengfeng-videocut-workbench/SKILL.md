---
name: chengfeng-videocut-workbench
description: Apply explicitly requested non-destructive timeline edits using verified workbench capabilities and revision readback.
---

# chengfeng-videocut-workbench

## Workflow
Require Runtime >=0.5.9 AND actual command/schema support for this upstream prerelease. Publicly paired v0.4.11 does not meet the documented requirement; stop if unsupported. Locate exact project, revision, word or clip ID; distinguish overlay from insertion that extends duration and visual removal from deleting audio. Use only supported operations and existing authorization. Review ambiguous instances or expanded impact. Submit through product API with expected revision; reread after each operation. On timeout reconcile original operation ID and state before retry; on conflict do not silently replay old approval. Do not invent insert/undo commands or delete source media.

## Output
An editable artifact or documented operational result, with source identity, revision, evidence, limitations and next required action.

## Acceptance checks
- Verify input provenance, permissions and actual tool capabilities; preserve original assets.
- Independently read back the requested result and distinguish proposal, execution and verification.
- Report missing runtime or incompatible versions rather than simulating native success.

Status: candidate; documentation reviewed, runtime not tested.

Source: https://github.com/Agentchengfeng/chengfeng-videocut-skills/blob/a33b43e08c34fa8beeb5e78498e852f4e80975a5/plugins/chengfeng-videocut/skills/chengfeng-videocut-workbench/SKILL.md
Attribution: chengfeng / AI产品自由 (2026). Original AIAJ summary; see ../../docs/chengfeng-integration.md.
