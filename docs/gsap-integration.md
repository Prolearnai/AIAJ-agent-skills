# GSAP and HyperFrames

Official GSAP skills repository: https://github.com/greensock/gsap-skills
Pinned source: https://github.com/greensock/gsap-skills/commit/aed9cfd3277740755f6bfc1155c7aa645403b760
Skill documentation license: MIT (copyright 2026 GreenSock). The eight entries are original AIAJ adaptations, not verbatim copies. The runtime and plugins have separate terms; upstream advertises free commercial use, subject to the applicable license.

- [gsap-core](https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-core/SKILL.md): blob 98639432f4112b664aa5e53cf5d8ea1a4697eff9
- [gsap-timeline](https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-timeline/SKILL.md): blob 1fed372b0e5276b2a207d80bc23f81180a0dff55
- [gsap-scrolltrigger](https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-scrolltrigger/SKILL.md): blob 6d8c09f2136c108595c9e0db859c4a39460e99cf
- [gsap-plugins](https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-plugins/SKILL.md): blob bb5f7483038adf26a889c8b2b85e3ef2cf0141dc
- [gsap-utils](https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-utils/SKILL.md): blob 367e405e027936ce6b5fb85ec996beb135715194
- [gsap-react](https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-react/SKILL.md): blob e2e51805457943cd4982fe792b858c14fa2c3c8f
- [gsap-performance](https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-performance/SKILL.md): blob 05792acf5b0ea7fd30042cdc5e91282e8e047898
- [gsap-frameworks](https://github.com/greensock/gsap-skills/blob/aed9cfd3277740755f6bfc1155c7aa645403b760/skills/gsap-frameworks/SKILL.md): blob 3c2df8611b61d0c97abb8d32ed922ce8207424e5

For websites use the appropriate interactive skill with accessibility and lifecycle checks. For video combine gsap-core, gsap-timeline, gsap-plugins and hyperframes, prioritizing HyperFrames' timed clip contract over generic web animation patterns. Do not use scroll triggers or unseeded randomness as video clocks. Keep assets local. Test forward/backward seek and render frames at explicit times.

Evaluation: create a deterministic title and chart sequence, test at 0/mid/end and non-monotonic times; test a reduced-motion responsive web page; exercise React and Vue/Svelte mount/unmount; measure representative browser frame timings. Then render a synthetic HyperFrames video and verify actual metadata and decoded frames. No evaluations have yet been executed.
