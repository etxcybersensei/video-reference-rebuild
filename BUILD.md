# Build and validation status

Public package prepared 2026-12-01. This is an agent skill with local evidence helpers, not a one-click video copier. Use an agent that can read images, run commands and write editable projects. The skill guides that agent through analysis, tool selection, theme implementation and review; the helpers do not automatically infer a complete style or generate a 3D scene.

## Package

- `SKILL.md`: conversational intake, analysis, theme creation, production and review workflow.
- `assets/CARD.md`: reusable theme card template.
- `scripts/`: preflight, bounded frame/audio evidence, candidate cuts, dense caption frames, source-aligned pair sheets and SSIM/PSNR comparison.
- `references/`: environment, analysis, tool selection, card ownership, editable production, 3D reconstruction, acceptance and sources.
- `evals/`: scenario prompts and criteria; not guarantees or automatic rendered-video tests.

## What was actually tested

Initial five reconstruction pilots totalled 15.033 seconds / 451 frames at 540×960 / 30 fps. They demonstrated partial fidelity. Later work produced a 10-second reference reconstruction and an original 10-second robot-café example at 1080×1920 / 30 fps; both contained 300 frames and passed full decoding. Sampled images confirmed a one-frame caption pop in the newer implementation. Caption, sign and camera edits produced visible changes. A card and its video inputs also built and passed renderer lint after transfer to another temporary folder.

The reference reconstruction scored SSIM 0.657913 / PSNR 12.659311 dB at a normalized 540×960 comparison canvas. These are image-error numbers, not percent copied. Its visual fidelity remained partial: characters, lighting, framing and dressing differed. The reference had appeared in earlier trials, so it was not fully unseen across all development sessions. The historical freeze omitted some asset hashes. New cards must use a complete inventory.

Original source audio was preserved as a mixed track, not recreated. A later example-specific builder fix bypassed mix processing and trimmed decoded samples exactly; synthetic and real-source sample checks passed. That example builder is not distributed in this package; an agent must implement and verify its own theme/audio builder using the production guidance.

The original-content export measured −15.38 LUFS / −1.17 dBTP: peak passed, loudness missed its −14±1 target by 0.38 LU. The successful software-render attempt took 17m36s including fallback after parallel capture stalled; an earlier cancelled attempt took another 394 seconds. Those times are not predictions for other machines. Full-speed playback/listening and operator approval were not established in automated checks.

Three planning tasks were compared once per version: author-graded upgraded plans passed 13/13 checks versus 11/13 for the older version. These were written plans, not independent video-quality measurements. Later conversational-intake refinements received structural checks only; they have not been independently forward-tested.

## Limits

This provides a foundation for learning and building a theme. It does not guarantee complete replicas, original rigs/fonts/stems, source-grade 3D or professional music. Full-length production remains unproven. Presenter likeness and voiceover generation are outside the default scope. Card-only drafts stay hypotheses; rendered cards require review before approval. More budget may address specific asset, sound or rendering gaps; it does not replace camera matching, timing, lighting and iteration.

The private development references, raw renders and session records are not redistributed. The measurements above are a development summary, not a publicly reproducible benchmark. No production service, API key or paid account is included.
