# REA upstream provenance

Source: [morluto/rea](https://github.com/morluto/rea), pinned commit [09a6374afefa7cde2cbb8609a89661de4114977e](https://github.com/morluto/rea/commit/09a6374afefa7cde2cbb8609a89661de4114977e). MIT license, copyright 2026 morluto; external tools retain their own licenses.

The following documents were retrieved at the pinned commit:

- [Official skill v63](https://github.com/morluto/rea/blob/09a6374afefa7cde2cbb8609a89661de4114977e/.agents/skills/reverse-engineer-anything/SKILL.md) — blob 47cf8bf923e98462aacf880207e8ad7c38936737
- [Installation and readiness](https://github.com/morluto/rea/blob/09a6374afefa7cde2cbb8609a89661de4114977e/docs/getting-started/installation.md) — blob 9c09fc2f99f5f827ecf7cfd31c153b2bd439e860
- [Supported targets](https://github.com/morluto/rea/blob/09a6374afefa7cde2cbb8609a89661de4114977e/docs/reference/supported-targets.md) — blob b4fad121e917a1a6eb148e72c4ac1daef7d95265
- [MCP contracts](https://github.com/morluto/rea/blob/09a6374afefa7cde2cbb8609a89661de4114977e/docs/reference/mcp-contracts.md) — blob a9b88e5a6721aa0c1bc7e2d6b83c556e58cb8ef5
- [Responsible use](https://github.com/morluto/rea/blob/09a6374afefa7cde2cbb8609a89661de4114977e/DISCLAIMER.md) — blob 25157cc73c301e729c0ac897824976f300afa818

This AIAJ adaptation is an original summary, not an imported copy of the official skill or executable. Upstream setup can install the matching local MCP registration and instructions; a skill-only install does not. Check the current host and approved package version before using setup.

Evaluation fixtures: inspect a synthetic Electron tree with a known module graph; inspect an owned release archive with known members; use a compiled toy function with known inputs and expected outputs; test missing provider and unsupported target handling; verify sensitive fields are not exported; verify a reconstructed feature on deterministic fixtures. Record real results before promotion.
