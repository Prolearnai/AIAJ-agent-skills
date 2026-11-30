---
name: gsap-core
description: Create responsive GSAP tweens, easing, staggered entrances and accessible DOM or SVG animations.
---

# gsap-core

## Workflow
Select GSAP when sequencing or runtime control warrants it; respect the existing stack. Install a pinned compatible public gsap package after checking its runtime license. Use to for current-to-target, from for entrances, fromTo for explicit states and set for instantaneous changes. Prefer transform aliases and opacity; choose deliberate duration and ease. For repeated from tweens on the same property prevent premature rendering with immediateRender:false where needed. Use scoped selectors, gsap.matchMedia for responsive and reduced-motion variants, and revert on teardown. In HyperFrames use finite deterministic timeline-driven changes, never animate a timed clip's visibility or autoAlpha; animate its child instead.

## Output
An editable implementation or technical review, dependency versions, test evidence and known limitations.

## Acceptance checks
- Test initial, midpoint and final states, reduced-motion behavior and cleanup.
- Confirm appropriate runtime version and licensing; do not assume the skills repository MIT license covers the GSAP runtime.
- Report observed results separately from proposed behavior.

Status: candidate; no runtime evaluation performed.

Source: https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-core/SKILL.md
