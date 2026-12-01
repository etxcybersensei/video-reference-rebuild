# Method and tool selection — quality first

Pick, per component, the route whose **quality ceiling reaches the reference**. Cost decides between routes that all meet the bar; it never justifies shipping one that does not. When a paid tool, asset or credit would close a visible gap, recommend it plainly and ask before spending (no accounts, trials, downloads or purchases without a yes).

## Decision procedure

1. **List the components** the card's theme needs: characters, sets/props, lighting/materials, camera, transitions, post (blur, bloom, DOF, grade), captions/type, music, SFX, render throughput.
2. **State the bar** for each from the reference evidence (a frame or strip that shows it), e.g. "ink outline 3–7 px, high-key soft shadows", "whip pans with heavy directional blur", "1-frame caption pop".
3. **List 2–4 candidate routes** per component (table below), with: quality ceiling vs. the bar, cost (money + render time + build effort), editability, licence, and what this machine can actually run (GPU? memory? measured s/frame).
4. **Prototype the riskiest component** at full resolution on one shot before committing (a 1–2 s test, measured).
5. **Recommend**: the first route that meets the bar. If only a paid route meets it, recommend that route with cost and expected gain and ask. If the free route is "close but visibly weaker", say so in the report and offer the paid upgrade — do not present it as equivalent.
6. **Record** the choice, the rejected alternatives and why, in the card's evidence or the job report.

## Candidate routes (checked 2026-11-30; re-check prices live before recommending)

| Component | Route | Quality ceiling | Cost | Notes |
|---|---|---|---|---|
| Stylized real-time 3D (toon sets, ball-head characters) | Three.js in Hyperframes (deterministic seek) | Good for flat toon materials, ink hull outlines, soft shadow maps; no path-traced GI | Free; CPU SwiftShader ≈ 4.8 s/frame at 1080×1920 in the first trial | Fully code-editable; motion blur by sub-frame accumulation |
| Same, higher fidelity | Blender EEVEE/Cycles + compositor | Higher (AO, soft GI, DOF, cloth) | Free software; needs GPU — rent RTX 4090 ≈ $0.34–0.89/h (RunPod, read 2026-11-22) | Editable .blend; Hyperframes can composite captions/audio over rendered plates |
| Character/prop assets | Procedural, authored locally | Matches simple primitive styles exactly | Build time only | Best when the reference is built from primitives |
| | Store assets (Fab, Sketchfab standard licence) | Saves modelling for complex props/characters | Per-asset prices; check licence (standard vs editorial, no standalone redistribution) | Material 3D asset choices need operator sign-off |
| Captions/type | Licensed font (e.g. Montserrat, OFL) as a measured substitute | Close when ink metrics are calibrated | Free | Source fonts are often unknown; disclose substitution |
| Music bed | Local synthesis (`synth_kit.py`-style) | Functional, simple; below most viral references | Free | Say when it is weaker |
| | Licensed library: Epidemic Sound Creator $9.99/mo yearly, Pro $16.99/mo (client work/ads); Artlist Music & SFX Social $9.99/mo yearly | Reference-grade production music + stems | Paid subscription (prices read 2026-11-07..22) | Check channel/platform scope; content published during an active plan stays covered |
| SFX | CC0 libraries (Kenney) + local synthesis | Good for UI pops, impacts, whooshes | Free (list each download first) | |
| | Generated SFX: ElevenLabs Sound Effects, Starter $6/mo (commercial) | Specific, bespoke sounds | Paid; no standalone redistribution of outputs | Ask before account/spend |
| Generative video (text/image → video) | Commercial video models | Can look polished but not frame-editable or consistent per character | Credits | Not a reconstruction route; use only for declared plates |

A free route is the default **only** when its prototype meets the bar. The local trials demonstrated editable toon scenes, but visual fidelity remained partial: characters, lighting, framing and dressing differed as well as depth of field and music. Do not claim the procedural/Three.js route met the reference bar merely because it rendered successfully.

## Render budget

Measure, don't guess: render one representative 1–2 s shot at delivery size, compute s/frame (separate startup), then estimate full time. Parallel workers help until memory or CPU saturates; record the worker count. Stop and report before a long low-fidelity batch.

## Spend against an observed gap

More money is not an acceptance check. Identify the failing dimension first, then propose a bounded upgrade and a small before/after trial at the same delivery settings. A stronger render machine primarily buys throughput; better assets or production tools may improve picture/sound only if they address the actual mismatch. Camera staging, timing, lighting and review still require work. Report expected benefit as a hypothesis until the output demonstrates it; do not keep buying retries without an agreed cap. No paid options in this table are recommendations at historical prices: re-check primary pricing and licence terms for the actual job.
