# Chengfeng video editing integration

Source: https://github.com/Agentchengfeng/chengfeng-videocut-skills/commit/a33b43e08c34fa8beeb5e78498e852f4e80975a5
Attribution: Copyright 2026 chengfeng / AI产品自由. Apache-2.0. [LICENSE](https://github.com/Agentchengfeng/chengfeng-videocut-skills/blob/a33b43e08c34fa8beeb5e78498e852f4e80975a5/LICENSE) and [NOTICE](https://github.com/Agentchengfeng/chengfeng-videocut-skills/blob/a33b43e08c34fa8beeb5e78498e852f4e80975a5/NOTICE.md). These are original operational summaries, not redistributed executable code or an installed plugin.

The upstream README identifies seven default plugin entry points and an embedded SVG motion skill. The reviewed plugin 0.10.11 / bootstrap 0.5.3 pairs with Runtime 0.4.11, which is insufficient for the new workbench's >=0.5.9 requirement. Do not bypass capability checks. Read the pinned [README](https://github.com/Agentchengfeng/chengfeng-videocut-skills/blob/a33b43e08c34fa8beeb5e78498e852f4e80975a5/README.md) and [workflow contract](https://github.com/Agentchengfeng/chengfeng-videocut-skills/blob/a33b43e08c34fa8beeb5e78498e852f4e80975a5/plugins/chengfeng-videocut/references/business-workflow-contract.md). The native speech workflow specifies authorized cloud ASR; a local ASR/FFmpeg route is a separate AIAJ adaptation and must not be represented as native Chengfeng functionality.

## Proposed AIAJ workflow
Use approved source footage or interview audio; obtain accurate word timestamps; create a reversible EDL; derive captions and cue-linked overlays; use Vox Director for narrative/visual direction and GSAP for motion; choose a validated rendering backend (Chengfeng or HyperFrames, not assumed interoperable); independently verify the final deliverable. Preserve original media. Cindy may serve as a local host only after connectivity tests.

## Evaluation fixtures
- English and Chinese synthetic recordings with known repeated phrases, stutters, pauses and technical vocabulary; compare EDL against human-reviewed expected ranges.
- Verify caption timing after removing a middle segment and after a subsequent revision; verify stale cue detection.
- Inspect real screen frames before and after adding an overlay; verify out-of-order seek, original audio preservation and 9:16/16:9 layout.
- Verify export metadata, decoded frames and human listening separately.
- Mock revision conflict, ambiguous clip target, timeout after write, missing ASR and incompatible workbench capability; verify no duplicate writes and no source destruction.
- Evaluate native release readiness and separate local rendering implementation before promotion.

No runtime installed, media processed, issue submitted or existing automation modified.
