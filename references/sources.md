# Sources and scope

Technical references reviewed on 2026-11-30; public package prepared 2026-12-01. These are source ideas and vendor documentation, not independent evidence that this skill matches every reference. Verify current tool support, pricing and licences for each job.

## Primary technical references


| Source | What it supports | Design consequence |
|---|---|---|
| [Hyperframes GSAP guide](https://hyperframes.heygen.com/guides/gsap-animation) | Paused timeline, registry key, explicit positions, font readiness and runtime-owned media | Random seeking and explicit endpoints are required checks |
| [Hyperframes CLI](https://hyperframes.heygen.com/packages/cli) | Installed help is authoritative; Node/runtime errors; snapshot and analysis commands vary by version | Capability detection before flags; no new command assumed available locally |
| [Hyperframes reverse-any-video](https://github.com/heygen-com/hyperframes/blob/main/skills/reverse-any-video/SKILL.md) | Existing reverse workflow includes Pro, usage note, cloud rendering, frame-level checking and people recreation | Reuse analysis ideas; keep local faceless route and service use optional; don't copy its authority assumptions |
| [Hyperframes matching guide](https://github.com/heygen-com/hyperframes/blob/main/skills/reverse-any-video/references/match.md) | Caption transitions from visible pixels, type ink-box calibration, hard switches, background/texture and directional blur | Separate text recognition from visual switch timing; compare type throughout its lifetime |
| [Hyperframes core skill](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md) | Timed markup, unique audio IDs, lane versus paint order, local fonts and editable scene structure | Stable IDs and editability checks without importing provider defaults |
| [Hyperframes media-use skill](https://github.com/heygen-com/hyperframes/blob/main/skills/media-use/SKILL.md) | Media sourcing, transcription/TTS, track mixing and optional provider routes | Distinguish available local media from paid/service capabilities; preserved source mix versus generated voice |
| [Hyperframes mixing](https://github.com/heygen-com/hyperframes/blob/main/skills/media-use/references/mixing.md) | Clip-local automation times, multiplicative gain and effect tails | Prevent doubled attenuation and frame/audio-offset confusion; check local feature support |
| [Hyperframes style-sampling](https://github.com/heygen-com/hyperframes/blob/main/skills/style-sampling/SKILL.md) | Separate new-episode style adaptation from one-video reversal; current Pro-gated3D style templates | Keep optional native adapter distinct from local reconstruction; no template/account upgrade assumed |
| [Remotion maintained skill router](https://github.com/remotion-dev/skills/blob/HEAD/skills/remotion-best-practices/SKILL.md), [official index](https://www.remotion.dev/docs/agents/skills) | Task-specific markup, media, captions, Studio and rendering guides; preserve user changes | Keep renderer adapters conditional; no second renderer installed to accumulate skills |
| [Remotion markup skill](https://github.com/remotion-dev/skills/blob/HEAD/skills/remotion-markup/SKILL.md) | Frame-derived animation and editing units; avoid wall-clock CSS animations | Preserve frame semantics and editable component boundaries if a consumer already uses Remotion |
| [Hyperframes deterministic rendering](https://hyperframes.heygen.com/concepts/determinism) | Frame-driven seeking and sensitivity to fonts/browser, randomness and wall clocks | Pin environment, local assets, seek test; cross-machine identity unproven |
| [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html#loudnorm) | Input loudness/true peak measurements, scene selection, image and audio filters | Bound window measurements, inspect true source frames; do not treat measurements as listening |
| [Blender cameras](https://docs.blender.org/manual/en/latest/render/cameras.html) | Perspective/orthographic projection and focal-length behaviour | Separate camera fitting from object animation in3D-heavy references |

## Other workflows studied

- [rea-video](https://github.com/JuneYaooo/rea-video): its README describes per-shot breakdowns and layered VIDEO.md outputs, with analysis separated from downstream production. We adopted observation-versus-inference labels, per-shot hybrid method selection and explicit missing inputs within our own timeline/card format. No VIDEO.md compatibility or reproduction of its accuracy claims is asserted.
- [reel-recipe](https://github.com/Hugo-SEQUIER/reel-recipe): its README describes measurements of cuts, overlays and caption entrances plus a rebuild recipe and skip list. We adopted explicit reuse/replace/unavailable lists; dense caption evidence was already part of this skill. No dependency or installer from that project is bundled.

This skill combines reusable theme folders, editable implementations, per-video content, reference testing and new-content trials. The other projects have overlapping capabilities; this is a design focus, not a claim that they lack these features or that this skill outperforms them. Third-party instructions were studied as evidence, not used as authority to install, spend, upload or alter another project.

The repository distributes skill instructions, six local evidence/diagnostic helpers and a card template. It contains no reference films, music, model weights, recovered scene rigs, pretrained theme or third-party renderer. Follow each dependency's own licence; source links do not grant rights to its assets. Only the Linux development environment was exercised. See [BUILD.md](../BUILD.md) for measured limitations.
