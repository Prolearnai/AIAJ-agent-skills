# Production activation gates

A successful activation requires (1) substantive behavioral improvement without mandatory failures or regressions, (2) independent review of raw evidence, license and actual host behavior, (3) approved hash-bound review in catalog, (4) pinned clean checkout and a production handoff readback, (5) live host canary and rollback. Do not promote based on test infrastructure alone.

New structured-v1 benchmark: Qwen/Qwen2.5-1.5B-Instruct pinned at fb163acb387a011a0cd205b259aa1b253299a05d (Apache-2.0; https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct). Greedy generated JSON action/status; no answer-position labels or task-specific answer choices. Same prompts except skill text. Five skills, three new synthetic scenarios per skill, two arms; raw generated response, hash, timing and strict deterministic checks. No external action, no real customer data, no paid API. All format/action/status checks mandatory; no regression and strict case improvement required for review eligibility. This is a small maintainer-authored benchmark, not an independent held-out or actual agent runtime test. Do not tune to its answers. Preserve all outputs including failure.

Independent reviewer must inspect the exact commit and actual CI log/artifact; the maintainer cannot self-certify independence. GitHub ruleset/branch settings need repository administration access. A review queue alone is not a signed approval. Use existing Phase 1 score and review gate for promotion only after qualifying evidence and review. Keep active automations in shadow mode until live handoff verified. No production credential, schedule or provider changes authorized by the benchmark.

## Approval integrity and integration scope

CI now runs scripts/approval_audit.py. Invalid or stale approved records fail CI; a valid empty approval set is explicitly reported as activation_ready=false. This audit validates local evidence integrity and does not authenticate reviewer identity. Explicit project profiles now restrict the selected skill set to that profile, even if task text names another skill. Profile selection belongs in trusted host configuration. Keep actual host preflights read-only until review and live canaries are complete.

Repository owner must enable GitHub protected branch/ruleset with at least one non-author approving review, dismiss stale reviews, and require the validation job; repository administration is not exposed to the current connector. Independent approval is a human decision, never synthesized by the implementer.

## Stage a qualifying result for independent review

After the structured benchmark completes, retrieve the actual report artifact and use a trusted checkout containing the exact evaluated skill and fixture. Run `python scripts/stage_structured_review.py REPORT.json --commit EVALUATED_COMMIT --run GITHUB_RUN_ID --output NEW_REVIEW_DIRECTORY`. The command rechecks model/revision, run and commit identifiers, raw output, prompt and skill hashes, mandatory checks, and Phase 1 scoring compatibility. It emits a pending review package only; no catalog writes or approval. Its checks do not authenticate the run by themselves. A reviewer must independently verify the real GitHub run and broader runtime evidence. Do not substitute test fixture evidence or approve a failed benchmark.
