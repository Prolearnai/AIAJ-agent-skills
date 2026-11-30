---
name: chengfeng-export
description: Render and independently verify a finished video from an approved edit ledger, captions and visual layers.
---

# chengfeng-export

## Workflow
Verify runtime capabilities, real inputs and current revisions. Inspect a dry-run export plan including duration, dimensions, frame count, audio and stale cue warnings. Export to a separate authorized output path, retaining original assets. The native export requires Chrome and managed media dependencies or FFmpeg >=6 for CLI installation; verify actual release requirements. Inspect decoded final frames at boundaries, overlays and captions, and compare metadata with plan using ffprobe. Report human listening as unverified unless a person actually listens. Do not silently alter upstream project data to fix an export. Distinguish output generation from independent verification.

## Output
An editable artifact or documented operational result, with source identity, revision, evidence, limitations and next required action.

## Acceptance checks
- Verify input provenance, permissions and actual tool capabilities; preserve original assets.
- Independently read back the requested result and distinguish proposal, execution and verification.
- Report missing runtime or incompatible versions rather than simulating native success.

Status: candidate; documentation reviewed, runtime not tested.

Source: https://github.com/Agentchengfeng/chengfeng-videocut-skills/blob/a33b43e08c34fa8beeb5e78498e852f4e80975a5/plugins/chengfeng-videocut/skills/chengfeng-export/SKILL.md
Attribution: chengfeng / AI产品自由 (2026). Original AIAJ summary; see ../../docs/chengfeng-integration.md.
