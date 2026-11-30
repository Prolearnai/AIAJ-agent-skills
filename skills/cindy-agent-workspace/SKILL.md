---
name: cindy-agent-workspace
description: Configure and evaluate Cindy as a multi-device agent workspace with local execution, reusable skills, model providers, MCP and coordinated agent teams.
---

# cindy-agent-workspace

## Workflow
1. Inventory the intended computer, operating system, data boundaries, existing agent harnesses, account entitlements and approved tools. Cindy's client is Apache-2.0; its hosted backend is not in the public client repository. Use an official vetted release and verify version. Source builds require Node.js >=22.13, pnpm >=11.25 <12 and Git LFS; inspect package installation effects before running.
2. Select local Skip Sign-In mode for a local-only pilot, or an explicitly authorized Cindy account for hosted features. Local mode does not provide server-backed device linking. Configure a supported Claude Code, Codex or Pi harness and an entitled model/provider; verify actual availability, limits and billing. For an existing gateway such as FreeLLMAPI, treat compatibility as a test hypothesis: inspect the installed provider UI/schema and protocol, run synthetic inference and tool-call tests, do not invent environment variables or assume a subscription permits proxying.
3. Create a narrowly scoped companion with a role, objective, allowed workspace, approved skills and explicit acceptance criteria. Named buddy creation requires a working model and initiates inference. Import or reference only reviewed skill versions through the actual supported runtime mechanism. A GitHub catalog is not an automatic installation.
4. Connect only approved MCP servers and plugins with minimal tool scopes, credential storage and confirmation policy. Inspect the actual live tool schema before use. For Pi, discovery and calls go through its documented gateway; configuration changes may require a new/restarted session. Do not treat application-level permission modes as OS-enforced isolation. Use a separate nonprivileged test workspace and OS controls where necessary.
5. For multi-device use, link only owned authorized devices under the intended account and explicitly enable the required remote permissions. Keep the execution computer online. Verify remote access with a synthetic file; project files remain on their host, while cloud companions may sync conversations, memory, skills and attachments. Review analytics settings and provider data policies. Do not expose remote control endpoints or share secrets.
6. For Orca collaboration assign a lead to divide work, define worker scopes, isolate changes (worktrees when supported), and independently verify results. Use task IDs and evidence, bounded concurrency, cancellation and idempotency. Do not assume switching harnesses preserves identical internal state. For scheduled routines use an explicit authorized objective, budget, stop conditions, receipt ledger and duplicate prevention. Verify any external action rather than treating a completed chat as a completed operation.
7. Evaluate on synthetic tasks before integrating existing production projects. Test offline behavior, denied permissions, revoked device access, interrupted connections, budget exhaustion and recovery. Keep existing schedulers unchanged until migration is explicitly authorized and end-to-end verified.

## Output
A documented, reproducible configuration or implementation with acceptance evidence, actual costs, tool and permission boundaries, rollback and unresolved issues.

## Acceptance checks
- Verify host version, provider inference, tool availability and a real synthetic task result.
- Test least privilege, local/cloud distinction, device revocation and session isolation.
- Verify scheduler and worker receipts; no duplicate external effects.
- Record actual account costs and dependencies; never claim a free unlimited model service.

Status: candidate; documentation reviewed, no runtime installation or integration tested.

See [pinned source and evaluation plan](../../docs/cindy-integration.md).
