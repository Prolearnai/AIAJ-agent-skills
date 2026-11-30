---
name: chengfeng-subtitle
description: Derive accurate captions from original word timestamps and the retained edit decision list without unnecessary retranscription.
---

# chengfeng-subtitle

## Workflow
Use the current transcript and EDL to map retained source words onto output time. Anchor caption text to stable word IDs; recompute timing after cuts. Separate spoken transcript from presentation text; verify names and technical terms, punctuation, reading speed and line breaks for the requested language. Flag missing or stale anchors, do not guess uncertain words, and preserve existing manual caption changes unless replacement is authorized. Review captions against actual audio and the intended aspect ratio.

## Output
An editable artifact or documented operational result, with source identity, revision, evidence, limitations and next required action.

## Acceptance checks
- Verify input provenance, permissions and actual tool capabilities; preserve original assets.
- Independently read back the requested result and distinguish proposal, execution and verification.
- Report missing runtime or incompatible versions rather than simulating native success.

Status: candidate; documentation reviewed, runtime not tested.

Source: https://github.com/Agentchengfeng/chengfeng-videocut-skills/blob/a33b43e08c34fa8beeb5e78498e852f4e80975a5/plugins/chengfeng-videocut/skills/chengfeng-subtitle/SKILL.md
Attribution: chengfeng / AI产品自由 (2026). Original AIAJ summary; see ../../docs/chengfeng-integration.md.
