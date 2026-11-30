# Cindy integration and provenance

[Upstream](https://github.com/makecindy/cindy) at [pinned commit 520812799a395d72acd84e724a807fa98905e38c](https://github.com/makecindy/cindy/commit/520812799a395d72acd84e724a807fa98905e38c). Client license Apache-2.0. Original AIAJ operational summaries, not imported runtime code. Documentation at this commit may describe unreleased capabilities; verify the actual installed release.

- [README.md](https://github.com/makecindy/cindy/blob/520812799a395d72acd84e724a807fa98905e38c/README.md) — blob 56c59f16823b1a92036020a07d9ba4783362070a
- [AGENTS.md](https://github.com/makecindy/cindy/blob/520812799a395d72acd84e724a807fa98905e38c/AGENTS.md) — blob 6473b1f0813982d796b17128e3178beaecfcf7e5
- [LICENSE](https://github.com/makecindy/cindy/blob/520812799a395d72acd84e724a807fa98905e38c/LICENSE) — blob d645695673349e3947e8e5ae42332d0ac3164cd7
- [package.json](https://github.com/makecindy/cindy/blob/520812799a395d72acd84e724a807fa98905e38c/package.json) — blob a1c1881e1be20c4b7478dae7d2f769a6b3cf11da
- [docs/README.md](https://github.com/makecindy/cindy/blob/520812799a395d72acd84e724a807fa98905e38c/docs/README.md) — blob 8e7cfbb0c0f1b2b71cb4e6bf1628d548fdd5dc84
- [docs/mcp-apps.md](https://github.com/makecindy/cindy/blob/520812799a395d72acd84e724a807fa98905e38c/docs/mcp-apps.md) — blob de2c601acf67fc84fb34d42ae0ec1ded5bcbb6ef
- [docs/dev-rules/plugin-security-and-authoring.md](https://github.com/makecindy/cindy/blob/520812799a395d72acd84e724a807fa98905e38c/docs/dev-rules/plugin-security-and-authoring.md) — blob b26f61773ebb886cf6620938bfa4d7bdf0e5dd3d
- [docs/dev-rules/remote-and-mobile-adaptation.md](https://github.com/makecindy/cindy/blob/520812799a395d72acd84e724a807fa98905e38c/docs/dev-rules/remote-and-mobile-adaptation.md) — blob 3a5422c74b5ee77e64017975ef0e7741e1a57b3c
- [docs/dev-rules/orca-team-architecture.md](https://github.com/makecindy/cindy/blob/520812799a395d72acd84e724a807fa98905e38c/docs/dev-rules/orca-team-architecture.md) — blob 5eb80063594c495c28a818881c1c1bcccd3136f6
- [docs/examples/model-catalog.md](https://github.com/makecindy/cindy/blob/520812799a395d72acd84e724a807fa98905e38c/docs/examples/model-catalog.md) — blob 26470cc1c91685ac06a5de84b77109ae7b00103e
- [docs/product-rules/goal-mode.md](https://github.com/makecindy/cindy/blob/520812799a395d72acd84e724a807fa98905e38c/docs/product-rules/goal-mode.md) — blob fa5392ee1c91d2c3df3d3bf369871e01fed52cf6
- [apps/desktop/resources/system-skills/cindy-plugin-creator/SKILL.md](https://github.com/makecindy/cindy/blob/520812799a395d72acd84e724a807fa98905e38c/apps/desktop/resources/system-skills/cindy-plugin-creator/SKILL.md) — blob 8306b19def7950bb6e190d7be256fa14997c379e

## Proposed evaluation
- Install an official release in an isolated nonprivileged desktop test environment. Review telemetry and sign-in mode.
- Use an entitled model to complete a synthetic local file task; test scoped denial and cancellation.
- Load one reviewed AIAJ skill using the supported runtime mechanism; demonstrate retrieval and execution.
- Evaluate gateway compatibility using harmless prompts, tool calls, streaming and cost evidence, without production data.
- If authorized, link an owned phone and desktop, test a synthetic file and revoked-device behavior. Record cloud dependency.
- Create a lead/worker team for a toy code task; inspect independent verification and worktree isolation.
- Test one scheduled non-side-effecting routine; verify run receipts, failure handling and duplicate controls.
- For plugin authoring, build a minimal read-only plugin in a matching host and test declared permissions and package/install separately.

No installation, inference, device access, plugin build or production migration has occurred. Existing jobs and credentials remain unchanged.
