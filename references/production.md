# Editable production and sound

## Authoritative per-video timeline

Use this JSON shape, adapting fields to the renderer without creating another competing timing record:

```json
{
  "schema": 1,
  "mode": "reconstruction",
  "card": "design-card/CARD.md@0.1",
  "fps": "30000/1001",
  "canvas": [1080, 1920],
  "duration_frames": 180,
  "commentary": false,
  "shots": [{
    "id": "s01", "start_frame": 0, "end_frame": 90,
    "reference_frames": [0, 90],
    "script": "One exact on-screen line",
    "components": [{"id": "title", "type": "text", "editable": true}],
    "assets": [],
    "motion": [{"target": "title", "start_frame": 0, "duration_frames": 12,
      "from": {"opacity": 0, "y": 30}, "to": {"opacity": 1, "y": 0},
      "ease": "power3.out", "evidence": "reference frames 0..12; estimated"}],
    "readable_hold_frames": 60,
    "transition_out": {"kind": "cut", "duration_frames": 0}
  }],
  "audio": {
    "source_policy": "licensed replacement",
    "music": [], "ambience": [],
    "sfx": [{"id": "impact-01", "start_frame": 12, "asset": "assets/sfx/impact.wav",
      "gain_db": -8, "purpose": "title settles"}]
  },
  "assets": [{"id": "impact-01", "path": "assets/sfx/impact.wav",
    "source": "authored locally", "license": "project-owned", "sha256": "record after creation"}]
}
```

This is an illustrative excerpt, not a complete 180-frame job. Intervals are `[start_frame,end_frame)`; all frames must be covered or intentionally blank. Validate unique IDs, positive durations, bounds, asset existence, text spelling and intended overlaps before rendering. Adaptation records a piecewise reference-frame → output-frame mapping instead of assuming the same timestamps. One-second/fps approximations do not replace rational arithmetic.

## Build in layers

First match static composition: actual type metrics and line breaks, then geometry/crop, then colour/texture. Calibrate type by visible ink, not nominal CSS size alone. Document substitute font differences rather than hiding them. Use local licensed fonts. Give text, masks, shapes, images and camera wrappers independent editable controls. Rebuild charts/UI as components where feasible. Use genuine source footage for footage; do not describe reconstructed overlays over an unchanged full-frame reference as a rebuilt video.

Match the main motion path and timing before adding blur, grain or tiny flourishes. Track direction, anchor, velocity profile, overshoot, overlap and rest. Choose easing to fit sampled positions; label fitted curves as estimates. Do not add camera moves where the reference is still. When masks, blur or 3D cannot be matched in the current renderer, prototype that effect before the whole piece. Pre-rendering an effect is a declared editability tradeoff, not equivalent to editable source layers.

## Hyperframes contract

Use the installed core/animation contracts and help, not copied newest flags. Root: unique `data-composition-id`, finite duration, source canvas and frame rate. Build a paused GSAP timeline; register under the matching `window.__timelines[id]`. Give tweens explicit positions, prefer explicit endpoints, and ensure random/backward seeking yields the same state. Transform wrappers around video rather than manually playing/seeking media. No wall-clock animation or unseeded random texture. Bundle scripts/fonts/media locally, preload needed fonts before measuring, and register the finished timeline only after async layout setup completes.

Nested compositions own their own timelines; the runtime maps their offsets. Every timed element needs a stable unique ID; audio without an ID can be omitted from the render mix. Keep timed clips present in markup for Studio editability. Track index controls the editing lane, not paint order; use explicit z-index for compositing. Animate a child when visibility is owned by a timed clip. Preserve the operator's saved edits on revisions. Pin tested dependencies and record the browser/OS/render settings. A paused timeline's length does not override an explicitly shorter root duration. Check first and last output frames for accidental blank content.

Use `lint`, `check`, `snapshot` and `render` only after verifying installed help. With suitable supported flags, use one worker and low-memory/software rendering for the initial smoke/pilot. Don't upgrade merely to get optional analysis commands. Consult [environment.md](environment.md).

## Script and sound production

- Reconstruct exact on-screen language when requested. For adaptation, write hook → development → reveal → ending within the observed shot/reading rhythm. Keep visual directions and production notes off screen. Do not introduce unsupported factual claims.
- Caption switch frames come from the visible caption region, not solely from word-level ASR. Read/verify words separately, including names. If a word pops on one frame, use a hard set; do not replace it with an attractive fade. Reproduce blur/flash/wipe intervals only where observed. Measure background gradients at multiple times and texture pitch/offset before adding decorative noise. Test directional motion blur on the motion wrapper when the reference has it; symmetric blur is a different effect.
- Record whether the reference's soundtrack is authorized for direct reuse. If yes, a single original audio track can preserve sync; mute its duplicate copies. It remains a flattened mix, not editable stems. If reuse is unavailable, build replacement music/ambience/SFX stems with documented differences. Do not promise identical music from a genre prompt.
- Match music by dramatic function, pulse, timbre, density, harmonic mood and phrase length. Fit edits to musical phrases, not only a nominal BPM. Prefer an available licensed source with evidence of permitted use. Use generation only when available and authorized, with a bounded cost and provider data scope; save outputs and provenance.
- Place SFX on specific visible events with onset, attack, decay and tail. Separate impacts, whooshes, clicks, texture and environmental layers. Use stereo placement purposefully. Match silence and restraint; more sounds do not mean better production.
- Keep master and stems separate. Record gain/automation, fades, ducking when relevant, headroom and final encoded-file LUFS/true peak. For music-only work, a narration-versus-bed level gap is inapplicable. Targets follow reference measurements plus the requested delivery constraints; −14 LUFS is not a universal mandatory target. Prevent clipping and preserve deliberate dynamics.
- When using supported Hyperframes track automation, its event times are clip-local; convert from the timeline explicitly. A volume automation lane multiplies static track gain, so writing the same attenuation in both applies it twice. Keep one authoritative gain route, test the encoded result and allow effect tails to finish. Newer mixing attributes are conditional on installed-version support; bake a separate derived mix only when necessary and preserve its recipe/stems.
- Preserve sample rate and audio offset deliberately. Check the final file after AAC/other delivery encoding; encoder delay, crossfades, double playback and truncated tails can change the result. Measurements cannot prove perceived timbre or absence of artifacts. Request a listening check if no hearing-capable tool exists.

### When the user explicitly includes voice

Keep three separate modes in the report: **preserved original mix**, **new narration in an available voice**, and **voice recreation**. Supplied speech may be preserved once as part of an authorized reconstruction. When possible, stream-copy the original encoded track for exact audio preservation; if trimming/re-encoding is necessary, report the transformation and compare decoded samples/offset. Reusing speech is not TTS generation, voice cloning, editable clean narration or proof of an audio model's quality.

For a new narration script, use an available authorized TTS capability after checking language, pronunciation, timing controls, license, data destination and cost. Avoid automatic model downloads or accounts. First test a short line containing the hardest names, numbers and pauses. Record intelligibility, pronunciation, rate, emotion, sync and perceived voice similarity separately. Lack of an available synthesis engine is an explicit unsupported mode; keep the supplied soundtrack or produce the remaining visual work. Do not infer public release or paid external processing authority from a local video-reference request.

## Delivery layout

```text
job/
  report.md                 # intake, choices, progress, evidence, limitations
  timeline.json             # authoritative per-video script and timing
  design-card/CARD.md        # reference-derived reusable system
  evidence/                 # reference probes, source stills, rendered comparisons
  editable/                 # renderer entrypoint, local code/assets, lockfile
  audio/                    # available stems and mix recipe
  exports/                  # new versioned final and pilot files
```

Reuse an equivalent host layout instead of imposing these names. Supply credits and source hashes in the report/timeline; no duplicate provenance ledger. Reopen the editable project and check that intended controls work. Deliver a self-contained folder without secrets, node_modules, absolute asset links or unnecessary original uploads. Keep source files outside the rendered project's watched tree where practical.
