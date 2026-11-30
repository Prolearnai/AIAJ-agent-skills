---
name: chengfeng-cut
description: Create a non-destructive speech editing ledger from word-timed transcripts, correcting transcription and proposing removal of verbal mistakes.
---

# chengfeng-cut

## Workflow
Use real authorized source media and a verified word-level transcript. Retain immutable source IDs and timecodes. Correct transcription against a reviewed terminology dictionary and source script without changing meaning or timing. Scan separately for repeated sentences, abandoned phrases, corrected mistakes, stutters and discretionary filler; preserve intended emphasis and natural speech. Propose an edit decision list (EDL) with evidence, source ranges, risk and retained duration. Review ambiguous edits and obtain any required project review before committing. For the native product use the verified Runtime API and revision checks; do not write product JSON directly. The cut skill produces a ledger, not a rendered video. For English-language adaptation validate accuracy on English fixtures before use.

## Output
An editable artifact or documented operational result, with source identity, revision, evidence, limitations and next required action.

## Acceptance checks
- Verify input provenance, permissions and actual tool capabilities; preserve original assets.
- Independently read back the requested result and distinguish proposal, execution and verification.
- Report missing runtime or incompatible versions rather than simulating native success.

Status: candidate; documentation reviewed, runtime not tested.

Source: https://github.com/Agentchengfeng/chengfeng-videocut-skills/blob/a33b43e08c34fa8beeb5e78498e852f4e80975a5/plugins/chengfeng-videocut/skills/chengfeng-cut/SKILL.md
Attribution: chengfeng / AI产品自由 (2026). Original AIAJ summary; see ../../docs/chengfeng-integration.md.
