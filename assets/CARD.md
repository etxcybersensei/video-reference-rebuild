---
name: <card-id>
description: >-
  <one sentence: what a video made with this card is>. Theme rules only; per-video script/timing lives in each video's timeline.json.
version: "0.1"
status: hypothesis            # hypothesis → tested (after holdout) → approved (operator only)
learned_from: []              # training reference IDs (hash them in the evidence table)
held_out: []                  # reserved reference/window, not inspected beyond a coarse overview before freeze
canvas: { width: null, height: null, fps: null, scan: progressive }
implementation: { engine: null, entry: null, tokens: theme/tokens.json, build: theme/tools/build.py }
---

# <card-id> — video card

This is a template. Fill every rule from observed evidence (reference + timestamp/frame); write `unknown` where not established. Numeric values belong in `theme/tokens.json`; this file explains them and cites evidence. Nothing video-specific belongs here.

**What a video made with this card is:** format, length, narrative voice, visual medium, sound make-up. State what is out of scope (e.g. presenter likeness, voiceover).

## Evidence base

| Ref | Frames | Hard cuts | Median / p10 / p90 shot (s) | Loudness |
|---|---:|---:|---|---|

Method (tools, thresholds, sample density) and known blind spots (e.g. scene detection misses whips/dissolves).

## Look

Medium classification (vector / footage / 2D frame / real-time 3D / offline 3D / hybrid). Outline/contour, lighting, materials, post (bloom, vignette, grade, grain, motion blur, DOF), palette families by set, with reference frames. Mark anything not implemented.

## Components

Characters (proportions, face language, expressions, poses, headwear), props, sets, captions (font or licensed substitute, size, baseline, stroke, shadow, words per card, **switch and entry behaviour measured at source rate**). Each with the implementation entry point.

## Motion & camera

Camera rules (always moving? push/drift/arc ranges), shot-length distribution, transition kinds with frame counts and reference timestamps, character acting rhythm, graphic beats (in-world vs overlay).

## Narrative & script

Voice, tense, clause length, beat structure, one idea per shot, fact sourcing rule.

## Sound (music & SFX)

Reference mix measurements (LUFS, LRA, peak), music role, SFX on which events, levels for new videos, default kit and its quality ceiling, and the paid/licensed upgrade to recommend when weak. Original-audio preservation is a separate reconstruction mode.

## Do / Don't

Invariants and observed failures. For adaptations, list reuse / replace / unavailable: reusable structure and rules, source-specific content/assets needing replacement or explicit permission, and missing inputs.

## Acceptance checks for any video made with this card

| Dimension | Check | Tolerance |
|---|---|---|
| Format | canvas, fps CFR, codecs, full decode | exact |
| Look | side-by-side vs comparable reference frame | judged; note differences |
| Character | silhouette, expression legibility at phone size | judged |
| Camera | no static shot > N s; transitions match declared kind; blur only on fast moves | judged at source rate |
| Captions | font/size/position per tokens; switch frames = timeline; entry behaviour | ±0 frames |
| Sound | cues on visual events; loudness target; true peak; no clipping | measured + operator listening |
| Editability | change one caption, one prop, one camera key → rebuild → visible | must pass |

## Holdout validation

Holdout window, render evidence, verdict per dimension (holds / partial / breaks / unsupported), and card misses found (each becomes a changelog entry).

## Known gaps

## Licences

Every bundled font, SFX pack and vendor library with its licence file path.

## Changelog

- 0.1 (<date>) — learned from N training refs; frozen before holdout (sha256 file).
