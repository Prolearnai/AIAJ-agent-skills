# HyperFrames upstream provenance

Source: [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes), pinned commit [426cdc0d006ffb7f601c8917eeb7b180ec9e3f90](https://github.com/heygen-com/hyperframes/commit/426cdc0d006ffb7f601c8917eeb7b180ec9e3f90). Framework license: Apache-2.0. Separate cloud services, model access and assets have their own terms and costs.

Reviewed documents at pinned commit:

| Document | Git blob SHA |
| --- | --- |
| [README](https://github.com/heygen-com/hyperframes/blob/426cdc0d006ffb7f601c8917eeb7b180ec9e3f90/README.md) | 77016d98e924d47eb1e34e2faf75b25647da8d4c |
| [LICENSE](https://github.com/heygen-com/hyperframes/blob/426cdc0d006ffb7f601c8917eeb7b180ec9e3f90/LICENSE) | ae06b37e1c5116ccfaa615ac25ec1aabf5658d8c |
| [AGENTS.md](https://github.com/heygen-com/hyperframes/blob/426cdc0d006ffb7f601c8917eeb7b180ec9e3f90/AGENTS.md) | b1b1b6762eda0db68c68d3c47543b4cde02e4ab6 |
| [Core skill](https://github.com/heygen-com/hyperframes/blob/426cdc0d006ffb7f601c8917eeb7b180ec9e3f90/skills/hyperframes/SKILL.md) | 729e73521abd66b786b8a7bafa318f0d47d511eb |
| [CLI skill](https://github.com/heygen-com/hyperframes/blob/426cdc0d006ffb7f601c8917eeb7b180ec9e3f90/skills/hyperframes-cli/SKILL.md) | bd1c77bfcb8803eb40632de28dc5e2f296dd4db5 |
| [Registry skill](https://github.com/heygen-com/hyperframes/blob/426cdc0d006ffb7f601c8917eeb7b180ec9e3f90/skills/hyperframes-registry/SKILL.md) | 4c41be231c7fe4a09840c04fd53efb924d165c51 |
| [Media skill](https://github.com/heygen-com/hyperframes/blob/426cdc0d006ffb7f601c8917eeb7b180ec9e3f90/skills/media-use/SKILL.md) | 2ec9a59a43407fe7e178a821a41592b866b48b34 |
| [Vertical video](https://github.com/heygen-com/hyperframes/blob/426cdc0d006ffb7f601c8917eeb7b180ec9e3f90/skills/hyperframes/references/types/vertical.md) | cb3c2521cad7027de45cbca9ff437cc08cab30dc |
| [Talking-head overlays](https://github.com/heygen-com/hyperframes/blob/426cdc0d006ffb7f601c8917eeb7b180ec9e3f90/skills/hyperframes/references/overlays.md) | 1a7586292aa4d3849e429357c857ffc76aadc4ba |

Original AIAJ adaptation; not a complete copy or native installation. Upstream core skills also include reverse-any-video and style-sampling (described as Pro features), and optional Figma, Remotion migration, and slideshow skills. Read the relevant official skill and check current version/entitlements before use.

## Evaluation fixtures
- Render a synthetic 10-second 1080x1920 branded title and chart with no network or paid media calls.
- Test 30-second talking-head composition using authorized existing footage, captions, and B-roll; inspect hook and CTA frames.
- Verify editability by changing title text and re-rendering.
- Test missing asset, invalid timing, and render failure handling; record lint/check output, actual ffprobe metadata and visual results.
- Compare repeated renders of a deterministic fixture; assess frame equivalence rather than assuming file hashes must match.
