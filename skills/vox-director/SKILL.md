---
name: vox-director
description: Direct editorial paper-collage explainer videos and advertisements using structured narrative beats, layered artwork, motion, narration and captions.
---

# Vox Director — editorial collage production

## Workflow
1. Establish topic, verified facts, audience, intended duration, language, platform, aspect ratio, source assets, rights and budget. Use an independent editorial collage aesthetic, not another publisher's identity or branding. Choose a narrative arc: hook/context/payoff for explainers; problem/solution/proof/CTA for ads; timeline for history; myth/fact for corrections.
2. Draft a structured beats.json with project metadata, theme, arc, aspect, narration, and beats containing headline, scene, palette, mood and timed shots. Start with a meaningful visual hook on frame zero; favor about 6–8 short beats in 30 seconds, adjusted to actual narration and content. Use wide/detail contrast and varied cuts, not arbitrary speed. Review the beat map before paid generation; reuse approved formats for authorized recurring work.
3. Separate art direction from motion. Compare 3–4 low-cost or locally mocked style directions where useful: editorial newsprint, retro print, modernist typography, ink illustration, or original branded collage. Use a consistent paper texture, distinct cutout layers, visible edges, shadows, high contrast and short readable headlines. Check each still before animating; keep text and logos as editable local overlays when fidelity matters.
4. Choose mode: B-roll generates illustrative material from a topic; A-roll edits supplied presenter footage with original audio; C-roll anchors an authorized product/photo as a cutout; host mode composites an authorized speaking presenter with a separate background plate. Preserve likeness, product labeling, identity and original logos. Do not assume generated edits preserve them exactly; inspect actual frames. Use only consented voice/likeness assets and honor provider restrictions without bypassing content checks.
5. Choose one controlled camera movement per shot and independent element-level motion. Use push, pull, pan or parallax when appropriate; build tactile assembly through layered translation, rotation, stagger, easing and subtle shadow. Avoid morphing fixed lettering or faces. A free-first alternative is to compose existing licensed assets in GSAP/HyperFrames and render locally; this is an AIAJ adaptation, not an existing Vox Director provider integration. Use ffmpeg pan/zoom or Pillow keyframes when appropriate. Keep local frame rendering deterministic.
6. For upstream automation, inspect the pinned scripts and dependencies first. Atlas Cloud is the only implemented provider in the reviewed source. Python 3, Pillow, ffmpeg and ffprobe are required; ATLASCLOUD_API_KEY belongs in secret storage. Verify live model IDs, capabilities, pricing, data policy and aspect support before use. No paid calls, voice cloning, uploads of private footage or unapproved fallbacks. Confirm any necessary aspect approximation and spending beforehand. Persist job IDs and per-shot output status, avoid duplicate submissions, honor limits and bound retries.
7. Use actual narration duration and timestamps to align shots and captions. Keep voice consistent and intelligible, duck licensed instrumental music beneath speech, and preserve original audio for presenter edits. Inspect composition and crop for 9:16 or 16:9; keep face, headline and captions within safe areas. Assemble normalized clips using ffmpeg or the HyperFrames render workflow, verify audio mix and inspect decoded frames. Do not claim perfect lip-sync or pixel fidelity without measuring and reviewing.
8. Deliver the editable beat map, asset ledger, project sources and verified MP4 when requested. Publish only within authorized scope, and verify platform receipts separately. Keep unpublished media, credentials, and private production details outside the public skill repository.

## Output
A narrative beat map, style specification, shot and motion plan, asset and cost ledger, rendered MP4 when executed, and quality-control evidence. Distinguish script, storyboard, preview, render and publication states.

## Acceptance checks
- Facts and rights checked; no unsupported claims, misleading attribution or unapproved spending.
- Visual identity, text, presenter appearance and source audio reviewed against authorized inputs.
- Beat timing, captions, resolution, duration and audio verified using actual media and ffprobe.
- Local alternative and Atlas Cloud workflow explicitly distinguished; validate each before claiming compatibility.
- No paid retries or remote media uploads outside authorization; never use provider switching to bypass a refusal.
- Preserve editable project and report failures accurately.

Status: candidate; documentation reviewed, no runtime generation or provider connection verified.
