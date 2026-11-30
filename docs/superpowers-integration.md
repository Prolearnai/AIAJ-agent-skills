# Superpowers engineering methods: source and compatibility

Source: [obra/superpowers](https://github.com/obra/superpowers) at [22f0b463e7a5e579904dd6211a520321035526f7](https://github.com/obra/superpowers/commit/22f0b463e7a5e579904dd6211a520321035526f7), commit message identifies v7.0.2. MIT license verified from upstream LICENSE (blob abf0390320aa14406af7a520b9b0739fdda9bf08); copyright 2025 Jesse Vincent; [license copy](licenses/superpowers-MIT.txt). These are original AIAJ adaptations, not a native plugin install or redistribution of executable hooks.

- [brainstorming](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md) — blob 9eb0edc7fedf26e1d3e2f3f223e5bcc5058aed6a
- [diagnosing-superpowers](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/diagnosing-superpowers/SKILL.md) — blob dda2692d528574c410b118a6de545d6afc7eb047
- [dispatching-parallel-agents](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/dispatching-parallel-agents/SKILL.md) — blob 3fa091b348bbe0a18eaa0e17e9092c97f7005cbe
- [executing-plans](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/executing-plans/SKILL.md) — blob ea23196d745043eefb0287387112825d2ca99f05
- [finishing-a-development-branch](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/finishing-a-development-branch/SKILL.md) — blob fa8aecaf8813f1b19d19996f7957d1b0121f2d9c
- [receiving-code-review](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/receiving-code-review/SKILL.md) — blob 950da7b74bf6dbed6b8726d12ddadd65a9f5fda7
- [requesting-code-review](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/requesting-code-review/SKILL.md) — blob 68d338a58ecdd8b77bfbb519b781ef223dbbb842
- [subagent-driven-development](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/subagent-driven-development/SKILL.md) — blob 45195787cb3f5d141af203e2fdc12f158be14522
- [systematic-debugging](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/systematic-debugging/SKILL.md) — blob 62fc752aaef59a8bbed5d305f4cadc60f8ae07ed
- [test-driven-development](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/test-driven-development/SKILL.md) — blob 46838cc9e893c06259e3bdad0fc2425b36242f15
- [using-git-worktrees](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/using-git-worktrees/SKILL.md) — blob 1381dacb3516b94382dd6ec736ede21ee8ede2b3
- [using-superpowers](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/using-superpowers/SKILL.md) — blob 069d578445805a28b8dacbf70cdf045e1673def0
- [verification-before-completion](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/verification-before-completion/SKILL.md) — blob 7d45333cc4a49c57a80df6c1fe2fa777a207afbc
- [writing-plans](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-plans/SKILL.md) — blob 4cf0275d88d67aa4ef09f4bbca9970ed6ff74a00
- [writing-skills](https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/writing-skills/SKILL.md) — blob 09d76b79dd4080fe4dcc9bfb3c54d05dbff8a563

## Compatibility
Upstream README (blob c5bb59fdaf17ba154e803c549cd71a73ef36c24b) documents native installations for Claude Code, Codex App/CLI, Cursor, OpenCode, Pi and other harnesses. Native hooks, shell helpers, worktree facilities, subagents and skill discovery depend on the actual host. The AIAJ adaptations use plain Agent Skills frontmatter and avoid upstream scripts, shell hooks and automatic installation. ChatGPT can retrieve text using the GitHub connector, but that does not install a native plugin or provide local access. Local agents can load reviewed copies through their supported skill mechanisms. Cindy/Paperclip compatibility requires actual runtime tests. If no subagent or shell exists, report that limitation and use an appropriate supported alternative; do not fake evidence.

## Evaluation plan
- Baseline versus candidate: ambiguous feature request and already-authorized bounded change; assess intent accuracy and unnecessary interruptions.
- Synthetic reproducible defect: verify root-cause isolation, expected failing test, passing fix and wider regression suite; include unrelated regression to test disclosure.
- Simulated external write timeout: require readback and idempotency before retry; incomplete delivery cannot be claimed as success.
- Parallel worker conflict fixture: verify scoped ownership, no duplicate writes and honest worker evidence.
- Review wrong or empty diff range; detect and correct rather than approving nonexistent changes.
- Skill-authoring comparison: measure task success, failures, cost and latency; require human-reviewed approval and integrity hash before production promotion.

No native install, hooks, runtime tests, automatic task migration or behavioral evaluation performed by this change. Structural checks are not evidence of improved agent performance.
