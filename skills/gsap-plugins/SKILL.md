---
name: gsap-plugins
description: Select and register GSAP plugins for typography, SVG motion, layout transitions and interactive effects.
---

# gsap-plugins

## Workflow
Identify the smallest plugin set: SplitText and ScrambleText for typography, Flip for layout transitions, DrawSVG and MorphSVG for vector effects, MotionPath for path movement, Draggable and Inertia for interaction, Observer for input, and CustomEase for motion curves. Import from the public package, register once before use, and check current runtime license terms. Preserve text accessibility and revert split markup when done. Test plugin-specific requirements and avoid reliance on input-driven physics in deterministic video; predefine or verify all seekable motion for HyperFrames.

## Output
An editable implementation or technical review, dependency versions, test evidence and known limitations.

## Acceptance checks
- Verify actual imports, plugin behavior, accessibility, cleanup and deterministic playback where required.
- Confirm appropriate runtime version and licensing; do not assume the skills repository MIT license covers the GSAP runtime.
- Report observed results separately from proposed behavior.

Status: candidate; no runtime evaluation performed.

Source: https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-plugins/SKILL.md
