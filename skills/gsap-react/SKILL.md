---
name: gsap-react
description: Implement scoped GSAP animations in React and Next.js with client lifecycle and cleanup.
---

# gsap-react

## Workflow
Prefer @gsap/react useGSAP with a container ref scope; register plugins before use. Use dependencies and revertOnUpdate when animations must rebuild, or gsap.context inside an effect with ctx.revert cleanup. Wrap deferred animation-creating handlers with contextSafe and remove event listeners. Run DOM animation only on client lifecycle, not SSR. Keep state and layout accessible without animation and respect reduced motion.

## Output
An editable implementation or technical review, dependency versions, test evidence and known limitations.

## Acceptance checks
- Test repeated mount/unmount, Strict Mode, dependency changes, SSR hydration and event cleanup.
- Confirm appropriate runtime version and licensing; do not assume the skills repository MIT license covers the GSAP runtime.
- Report observed results separately from proposed behavior.

Status: candidate; no runtime evaluation performed.

Source: https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-react/SKILL.md
