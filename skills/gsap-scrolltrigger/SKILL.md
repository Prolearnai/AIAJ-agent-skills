---
name: gsap-scrolltrigger
description: Build responsive scroll-driven web animations, pinning, scrubbing and cleanup with GSAP ScrollTrigger.
---

# gsap-scrolltrigger

## Workflow
Register ScrollTrigger once, specify trigger and start/end relative to the viewport, choose toggleActions for discrete playback or scrub for scroll-linked progress. Put triggers on top-level tweens/timelines, not children of a sequenced timeline. Animate children rather than the pinned element. Refresh after actual layout changes; remove development markers and revert scoped instances on teardown. Offer reduced-motion and mobile alternatives. For HyperFrames video replace interactive scroll dependencies with deterministic explicit timeline times rather than assuming live scroll exists.

## Output
An editable implementation or technical review, dependency versions, test evidence and known limitations.

## Acceptance checks
- Test scroll in both directions, viewport resize, content loading, keyboard access and route cleanup.
- Confirm appropriate runtime version and licensing; do not assume the skills repository MIT license covers the GSAP runtime.
- Report observed results separately from proposed behavior.

Status: candidate; no runtime evaluation performed.

Source: https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-scrolltrigger/SKILL.md
