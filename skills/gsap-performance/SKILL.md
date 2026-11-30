---
name: gsap-performance
description: Optimize GSAP animation performance and reduce browser layout and rendering overhead.
---

# gsap-performance

## Workflow
Prefer transforms and opacity over layout properties; batch DOM reads and writes, stagger similar elements, limit simultaneous work and reuse timelines. Use quickTo for frequent interactive value updates; use will-change only when needed. Remove unused animation instances, debounce layout-triggered refreshes and test on representative devices. Measure actual frame times, layout cost and memory rather than promising 60 fps. For video use deterministic seeking and validate render time separately from browser playback speed.

## Output
An editable implementation or technical review, dependency versions, test evidence and known limitations.

## Acceptance checks
- Profile representative desktop and mobile fixtures, compare before/after frame timings and check lifecycle leaks.
- Confirm appropriate runtime version and licensing; do not assume the skills repository MIT license covers the GSAP runtime.
- Report observed results separately from proposed behavior.

Status: candidate; no runtime evaluation performed.

Source: https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-performance/SKILL.md
