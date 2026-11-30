---
name: gsap-frameworks
description: Integrate GSAP into Vue, Nuxt, Svelte and other component frameworks with scoped lifecycle management.
---

# gsap-frameworks

## Workflow
Initialize after DOM mount, use a component root reference and gsap.context to scope selectors, and revert in unmount or equivalent cleanup. Register plugins once and lazy-load only when useful. In SSR frameworks run DOM operations client-side and refresh scroll positions after asynchronous DOM updates. Keep reduced-motion variants and test multiple instances without cross-component effects.

## Output
An editable implementation or technical review, dependency versions, test evidence and known limitations.

## Acceptance checks
- Test mount/unmount, repeated navigation, SSR, asynchronous layout changes and component isolation.
- Confirm appropriate runtime version and licensing; do not assume the skills repository MIT license covers the GSAP runtime.
- Report observed results separately from proposed behavior.

Status: candidate; no runtime evaluation performed.

Source: https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-frameworks/SKILL.md
