# Integration and promotion

## Discovery
Run `python3 scripts/acquire.py --limit 10` to produce a metadata-only report. GitHub Actions runs discovery weekly on Mondays at 12:23 UTC and on manual dispatch. Reports are workflow artifacts. No third-party instructions or code are installed or run. Public GitHub API limits apply; set a read-only token locally if needed.

## Review and promotion
1. Review the pinned candidate commit, individual skill license, dependencies, prompt-injection risks and requested tool permissions.
2. Create a proposed local adaptation in a branch. Preserve attribution where required.
3. Add representative task fixtures, negative cases and a baseline comparison; run in an isolated environment without production credentials.
4. Record measured results and reviewer decision in a PR. Only after review update catalog status to approved, add sha256 of the exact skill file and a structured hashed review reference as documented in docs/activation.md. Approval requires meaningful evaluation, not structural checks alone.
5. Pin consumers to the reviewed commit; roll back to an earlier reviewed revision if necessary.

## Consume
For a local clone, run `python3 scripts/resolve_skill.py research-verification`. The resolver rejects unapproved skills and recomputes the structured evaluation gate. See docs/activation.md for the schema and agent handoff. For a controlled evaluation only, add `--allow-candidate`. Agents with GitHub tools may read the catalog and skill file directly from a pinned revision, but must enforce equivalent approval, integrity and authorization checks. This repository does not install native ChatGPT or Claude skills or modify existing automations. Use the target runtime's supported skill installation mechanism and configure it separately.

## Verification
`python3 scripts/validate_skills.py` and `python3 -m unittest discover -s tests -v` test structure and engine behavior. They do not establish real-world domain skill effectiveness.
