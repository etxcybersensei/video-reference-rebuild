# Read the reference as a system

## Intake and bounded evidence

Resolve the exact original file, not a browser player screenshot. Preserve its hash, probe streams, dimensions, pixel aspect, rotation, frame rate rational, frame count when available, variable-rate indications, duration and colour tags. Do not infer constant rate solely from `avg_frame_rate`. For VFR sources use actual frame presentation timestamps; decide explicitly whether to preserve them or convert a derived copy and record the mapping.

Run:

```sh
python3 <skill>/scripts/media_evidence.py /absolute/reference.mp4 --out /absolute/new-evidence --start 0 --duration 30 --samples 12 --audio
```

The window is bounded to 120 seconds per invocation, and 64 stills. Longer references need explicit, purposeful windows. Metadata/hash cover the whole file; frames and loudness cover only the recorded window. The script does not label what it cannot infer: no automatic font recognition, semantic script, accurate beat grid or complete shot detector. `contact-sheet.png` is for orientation. Inspect single frames at full size for type and fine detail. Sampling may miss flashes, punch-ins, invisible edits and transitions.

Read original-rate consecutive frames around each suspected cut, sound event and motion change. FFmpeg's `select` scene score is useful for candidate discovery, but misses jump cuts and small changes. If the installed Hyperframes offers `measure cuts`/`measure frames`, inspect help, data flow and account requirements before using them. Neither automated route replaces checking adjacent source frames. For exact-frame extraction use decoded frame indices (`select=eq(n\,N)`, `-fps_mode vfr`) or actual PTS, not a rounded millisecond seek. Record whether a sampled still uses a requested timestamp or an established frame index.

## Series references, holdout and helpers

With several references of one series, reserve one (or a 10 s window) as the **holdout** before learning; look only at a coarse overview of it until the card is frozen. Learn from the rest. Helpers: `scripts/cut_candidates.py` (scdet cuts merged within 0.25 s + shot-length stats; lower bound), `scripts/caption_band.py` (consecutive source-rate frames of the caption band; read switch frames and entry pops), `scripts/pair_sheet.py` (source vs render at matching frames, with source offset). For caption entry behaviour, measure the text ink-box width on the first and third frame of each caption rather than judging tiles by eye: in the first trial the eye missed a ~0.85 scale pop that measurement showed on every clean caption.

## Classify the production medium first

Distinguish HTML/vector motion, recorded footage, illustration/collage, frame animation, 3D/CG character work and hybrids. A scene can contain several. Identify which visual area comes from recoverable source assets and which would need modelling, rigging, lighting, simulation or a new generative approximation. Missing source scenes cannot be recovered as editable 3D merely by probing an MP4. Hyperframes is a compositor/rendering runtime; it does not by itself recover original rigs, camera geometry or clean unseen backgrounds.

For 3D-heavy references, check available scene tools and source assets before choosing implementation. A supplied Blender/Three.js scene can be rendered as a declared source asset or integrated after a seek test; a new 3D scene needs its own modelling and matching trial. Replacing detailed 3D with flat SVG is a style substitution and likely a failed exact-reconstruction test even if editable. If only a caption/diagram segment is feasible, test that segment and report its coverage rather than extrapolating to the film. Do not inflate fidelity by playing the original whole frame or scoring unchanged source regions as newly rebuilt work.

## Annotate three linked tracks

1. **Picture:** scene boundaries; composition; text/OCR manually checked; type ink bounds; palette by region; clip scale/crop; texture; spatial depth; component identity; beginning/middle/hold/end poses. Start with a settled frame and measure geometry before fitting motion.
2. **Narrative:** exact on-screen words and their reveal order; what each beat communicates; how many ideas share a frame; when the viewer has time to read. In adaptation, draft new words to the same beat capacity rather than stretching an already busy scene.
3. **Sound:** music/ambience/SFX/silence; transient onset and decay; cuts and visual impacts relative to sound; phrase changes and end tails. Use a waveform/spectrogram plus actual listening where available. A transient is not necessarily a beat. Distinguish a measured tempo from a plausible tempo and a track title from an unverified guess.

Write these as frame-indexed shots/events in `timeline.json`; cite evidence from the card. For frame rate p/q, time is frame*q/p. Keep frame indices authoritative to avoid rounding a cut one frame late. Audio events may use sample indices when sub-frame precision matters. Never pretend the source gives original easing handles, clean layers or separated audio stems.

## Compact remake map before production

Use the existing `timeline.json` as the structured remake map; do not duplicate it in a mandatory `VIDEO.md` or `recipe.md`. For each shot, record its frame range, visible layers, picture/narrative/sound events, likely production medium, chosen remake route, required inputs and unresolved gaps. Keep **observed evidence** (visible text, measured cut, camera displacement) separate from **inferred origin** (filmed, generated, coded, rendered) with a reason and confidence. Recompression and plausible-looking pictures do not prove which tool made a shot. A recreation route may differ from the inferred original method.

For hybrid work, choose routes shot by shot: code for measured typography/UI, footage for recorded material, editable 3D for recoverable geometry, or explicitly declared generated plates. If generated plates are chosen, store the prompt, model/version, allowed input references, duration and continuity needs beside that shot; check the selected tool's current limits before batching. This adds no automatic model call or installation. Separate observed mixed audio from estimated/isolated stems; do not label imperfect separation as original stems.

Before adaptation, write a short **reuse / replace / unavailable** list in the existing card/report: reuse measured structure, pacing and style rules; replace source-specific words, identities, logos, footage and soundtrack unless authorized for that job; name inputs the user must supply. A reconstruction may retain authorized content/audio; an adaptation must not silently inherit it. When a breakdown becomes large, keep a compact shot index and link detailed evidence per shot rather than loading all raw data. Export another format only when a consuming tool needs it, with mappings/unsupported fields declared.

Before the first production render, put source and candidate calibration stills side by side and inventory the visible elements at the same frame. A value spoken in narration does not authorize adding a banner that the reference never shows. Recreate evolving charts as evolving charts, not their final state for the whole shot. A source camera close-up must not become an unrelated object translation caused by the wrong transform pivot. Missing details can be disclosed; extra story/layout elements belong only in an explicit adaptation. This check addresses observed errors from the supplied-video trial, not a hypothetical preference.

## Infer reusable rules conservatively

Compare repeated scenes to identify stable tokens/components. With one clip, mark repeated-pattern hypotheses as provisional. Separate constants (type roles, palette semantics, movement family) from variation (shot crop, sentence, particular illustration). A new video should reuse rules without inheriting unrelated claims, logos or creator-specific personal assets.

Classify assets as supplied source / explicitly reusable reference extraction / newly authored / licensed replacement / unavailable. For exact reconstruction, unavailable footage, fonts or music are material gaps. For adaptation, choose replacements by composition, sonic role and timing, and identify them. Do not call a stock replacement an exact duplicate.

## Choose the revealing pilot

Select 5–12 seconds when suitable, or a complete shorter reference. Include the signature move, densest type layout and one audio-visual synchronization event. If those live in different places, make two short excerpts with explicit time mapping. The pilot must test the difficult assumption; a static title is not evidence that a complex sequence can be matched.
