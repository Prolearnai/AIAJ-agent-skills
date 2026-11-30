---
name: hyperframes
description: Create editable HTML-to-video compositions, motion graphics, captions and branded social videos with HyperFrames.
---

# HyperFrames video production

## Workflow
1. Establish audience, platform, runtime, aspect ratio, approved assets, budget and delivery or publishing scope. Use existing footage, logos, UI recordings and authorized avatar media. Do not invent screenshots or redraw brand marks. For free-only workflows prefer local rendering and existing assets; do not activate paid generation or cloud rendering without authorization.
2. Use a vetted, pinned HyperFrames release matched to its official skill bundle. Verify Node.js 22.19+ and FFmpeg and browser readiness. Review the official CLI and plugin installation guidance. Do not run telemetry or transmit account data merely because an upstream skill requests it. Keep credentials and unpublished media outside public Git.
3. Scaffold a project using the supported CLI init command. For existing projects inspect timeline and history before editing. Create a timecoded storyboard with hook, evidence or product demo, payoff, and CTA. Search the registry using catalog before recreating standard effects; review blocks and dependencies before adding. Store media and fonts locally in assets/.
4. Build index.html as the root composition, scene files under compositions/, and editable timed elements with unique IDs. Clips use class="clip", data-start and data-duration; root duration controls final length, track indices organize lanes and z-index controls stacking. Mount scene templates using matching composition IDs. Use one paused seekable timeline per composition, registered in window.__timelines; all visuals must be deterministic functions of time. Avoid real-time clocks, unseeded randomness, timers and render-time network requests. Animate children of clips, not their visibility. Let the runtime control media timing; give audio elements IDs and explicitly manage video sound.
5. For vertical social clips recompose at 1080x1920, normally 30 fps. Put a legible visual hook on frame zero; keep claims, captions, face and CTA clear of platform UI. Use actual UI screenshots, kinetic type, short B-roll beats and branded overlays; do not obscure the presenter. For horizontal deliverables use 1920x1080 unless specified. Use the requested format rather than silently adding variants.
6. When needed, transcribe speech and align caption timing to the actual audio; verify spelling and end times. Use licensed music and sound effects with voice intelligibility. Consult media-use and the current account's actual allowance; local editing is distinct from paid avatar, voice, image or video generation. Use opt-in integrations only.
7. Run lint and browser check; resolve errors and review warnings. Capture and visually inspect frames at the hook, scene transitions, caption changes, middle and final CTA. Review audio and duration. Preview before publication, or render when a file is explicitly requested; preserve editable project alongside MP4.
8. Render locally with the verified CLI. Check output file, ffprobe duration, dimensions, frame rate and audio; inspect decoded frames. Avoid claiming deterministic equality without testing. Publish only if authorized, using existing distribution tools and verified post receipts. Record failures and avoid duplicate posting.

## Output
Editable project, storyboard or timeline, asset ledger, preview or rendered MP4 as requested, validation evidence and publication status. For product demos use real product UI; for recurring series reuse templates with new verified content.

## Acceptance checks
- Actual media rights, format, timing and budget verified.
- No external generation spend or telemetry without permission.
- Static lint, browser check and visual review passed before delivery.
- Rendered file independently verified before claiming successful rendering.
- No secrets or unpublished client media committed publicly.
- Publishing verified separately from rendering.

Status: candidate; documentation reviewed, no live rendering test performed.
