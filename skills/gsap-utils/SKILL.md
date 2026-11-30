---
name: gsap-utils
description: Map, clamp, normalize, interpolate and distribute animation values with GSAP utilities.
---

# gsap-utils

## Workflow
Use clamp for bounds, mapRange for scaling between ranges, normalize for progress, interpolate for intermediate values, snap for discrete steps, wrap for cyclic values and scoped toArray/selector for targets. Reuse function forms when applying the same mapping repeatedly. Keep units explicit and test boundary values. Do not use unseeded random, random stagger or shuffle for reproducible HyperFrames frames; precompute or use a seeded deterministic source.

## Output
An editable implementation or technical review, dependency versions, test evidence and known limitations.

## Acceptance checks
- Test range endpoints, out-of-range handling, units and repeatability.
- Confirm appropriate runtime version and licensing; do not assume the skills repository MIT license covers the GSAP runtime.
- Report observed results separately from proposed behavior.

Status: candidate; no runtime evaluation performed.

Source: https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-utils/SKILL.md
