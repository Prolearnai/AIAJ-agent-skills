---
name: gsap-timeline
description: Sequence GSAP animation beats with labels, nesting, timing and seekable playback.
---

# gsap-timeline

## Workflow
Use a timeline rather than chains of delays. Set shared tween defaults and place beats using absolute seconds, labels, relative offsets or previous start/end positions. Nest timelines with explicit placement; timeline duration follows child duration. Test play, reverse and seek where interactive playback is needed. For HyperFrames register one paused root timeline per composition under its matching window.__timelines key; manually nested child timelines must not be paused. Keep all motion finite and seekable, avoid timers and random or network-dependent visuals, and verify clip and composition durations.

## Output
An editable implementation or technical review, dependency versions, test evidence and known limitations.

## Acceptance checks
- Test forward and out-of-order seeking, overlaps, labels and final duration.
- Confirm appropriate runtime version and licensing; do not assume the skills repository MIT license covers the GSAP runtime.
- Report observed results separately from proposed behavior.

Status: candidate; no runtime evaluation performed.

Source: https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-timeline/SKILL.md
