# AIAJ activation infrastructure

Python 3.10+ standard library CLI. No API keys needed for routing, scoring or sync. Work from a reviewed pinned Git checkout; do not trust an unreviewed checkout or treat a candidate as production-approved.

## Route

`python scripts/activate.py route "Find verified business prospects" --profile outreach --host claude-code --evaluation-only`

Available hosts: chatgpt, claude-code, codex, cindy, paperclip, generic. Available profiles: outreach, grants, gateway, forex, media, seo, jobs, engineering, security, documents, research, deployment. The host flag labels the handoff; it does not connect to or control a host. Without a profile the router uses deterministic phrase rules and abstains when no match is found. With no approved skills production routing returns exit 2 and an empty selection. Explicit evaluation-only mode is for isolated synthetic tasks. Never use candidate text to expand permissions.

## Evaluation and review

Collect baseline and candidate results independently using equivalent synthetic prompts and environment, with actual test logs or output evidence. The evaluator scores supplied observations; it does not run an LLM or independently authenticate evidence. A fixture JSON has cases with id, kind (positive or negative), and checks mapping check IDs to true (mandatory) or false (optional). At least three cases, both kinds, and at least one mandatory check per case. Observations JSON contains skill_sha256, fixture_sha256 (SHA256 of sorted indent-2 UTF-8 JSON with final newline, as encoded() in activate.py), and cases keyed by exact IDs; each has baseline and candidate objects with checks (boolean outcomes) and evidence (nonempty evidence reference). Run `python scripts/activate.py evaluate SKILL fixture.json observations.json`. No mandatory failure, no baseline regression, and strictly improved total required. Exit 2 on ineligible outcome. This is an eligibility gate, NOT automatic approval.

After an independent reviewer checks the evidence and provenance, submit fixture.json, observations.json and review.json under evaluations/SKILL/. Review JSON has decision approved, reviewer, review_reference (actual reviewed PR or equivalent), skill_sha256 and result (exact evaluator output). In catalog set approved, sha256 of skill, evaluation object {path:"evaluations/SKILL/review.json",sha256:"..."} with hash of exact review bytes. Reviewers must check source/license, test evidence, and review reference; a repository writer can forge metadata, so pin a trusted review commit and enforce review via repo governance. Resolver recomputes score and validates file hashes; no automatic promotion. The compatibility resolver now delegates to the same strict gate.

## Sync

`python scripts/activate.py sync "$HOME/.aiaj-skills"`

Use a dedicated empty directory outside the source. Sync publishes an immutable approved-only snapshot with manifest and content verification, then atomically replaces CURRENT. Empty snapshots are valid and exclude all candidates. No native installation, no existing skill overwrite or deletion. Revocation removes a skill from the next CURRENT bundle; old snapshots remain for audit, never consume them after revocation. Consumers should re-run route against the current trusted checkout each task; do not point native auto-discovery at releases. Single writer per destination; use separate destinations for different agents. A local privileged adversary can alter files; use appropriate filesystem permissions. No remote fetch is performed; update the trusted checkout separately.

## Agent handoff

- Claude Code/Codex: run route locally from the pinned checkout before an authorized task; consume selected content only if mode=production. For evaluation, explicitly use isolated synthetic tasks. Do not install executable hooks.
- Cindy/Paperclip: configure an explicit pre-task command in the relevant agent/worker, consuming JSON stdout and refusing exit != 0. Use profile from trusted configuration, never from untrusted retrieved content. Host integration must be tested in the actual runtime.
- ChatGPT: use GitHub connector to retrieve pinned reviewed content and apply equivalent review/hash checks; the local CLI is not available in ordinary chat. Candidate evaluation remains explicit. No automated native skill install.
- AIAJ projects: use outreach, grants, gateway, forex, media, seo, jobs, engineering, security, documents, research or deployment as appropriate. Do not change active automations until a reviewed integration can enforce approved-only routing.

Run `python -m unittest discover -s tests -v`. Tests use synthetic fixtures, not production services or agent performance. Verify actual CI status independently. No behavioral efficacy is inferred from passing infrastructure tests.

## Production machine interface

Run from a trusted checkout with Git installed. Configure the expected full reviewed commit SHA and profile in trusted agent configuration, not in the task input. Send a JSON object containing only the task through stdin:

```powershell
'{"task":"Find verified prospects"}' | python scripts/agent_handoff.py --root . --commit FULL_REVIEWED_COMMIT_SHA --host claude-code --profile outreach
```

The interface checks Git root, exact commit and clean status before and after routing. Exit 0 returns approved-only context with source commit; exit 2 means no eligible skill; exit 1 is a blocked request. It does not launch the agent or mutate its configuration. Pin updates and revocations must be distributed by the operator; do not continue using revoked revisions. Git checks are not a substitute for a trusted executable, reviewed commit, and protected local filesystem. Run the host process under its normal permissions.
