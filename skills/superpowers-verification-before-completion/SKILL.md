---
name: superpowers-verification-before-completion
description: Require fresh, direct acceptance evidence before reporting work completed, fixed, deployed or passing.
---

# superpowers-verification-before-completion

## Workflow
For each claim, name the exact evidence needed. Check the current artifact, revision, environment and actual result. Report only the state supported by that evidence.
- Code committed is not CI passed; CI passed is not deployed; deployed is not verified application behavior.
- Request sent or SMTP accepted is not delivery; draft prepared is not submitted; submission requires receipt or authoritative readback.
- Old test results do not verify changed code. Run fresh checks or mark the current state unverified.
- If an external action may already have succeeded, reconcile before retrying. Do not invent receipts or infer success from silence.
- Preserve genuine partial successes. Separate completed, failed, blocked and unverified steps.

## Output
Claim-by-claim status with current evidence references, actual test outcomes and unresolved checks.

## Acceptance checks
- Each material claim matches observable, fresh evidence.
- Unknown states stay unknown; never hide confirmed success or failure.
- Respect authorization and tool limits.

Status: candidate; shortened after observed regression in run 46509216333. Behavioral re-evaluation required.

Original AIAJ adaptation of [Superpowers verification-before-completion](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md). Copyright (c) 2025 Jesse Vincent. MIT; see [license](../../docs/licenses/superpowers-MIT.txt). Earlier detailed procedure: [reference](references/full-procedure-v0.1.0.md).
