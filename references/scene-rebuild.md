# Character animation and 3D scene reconstruction

Read when reference analysis finds substantial built scenes, animated characters, depth or camera movement. This is a reconstruction method, not automatic recovery of the original 3D project. A single flattened view usually leaves hidden geometry, material settings and rigs unresolved. Match observable output; do not claim recovered source assets.

## Choose the required fidelity route

| Available evidence/assets | Viable route | Claim permitted |
|---|---|---|
| Original scene, textures, rig and license | Reopen/render in matching engine; use Hyperframes for composition/captions/audio if useful | Editable scene preservation after verifying controls |
| Multiple source views, clean character sheets or individual scene assets | Reconstruct scene and fit camera/poses, then compare representative action | Newly authored reconstruction, original rig unknown |
| Flattened MP4 only | Measure visible scene and prototype a limited reconstruction; source-crop individual subassets if permitted | Approximation with explicit component and coverage limits |
| Only still image | Build static composition/hypothesized motion as requested | No recovered timing, unseen scene or sound claim |

Choose Blender/Three.js/another scene tool only when actually available or setup is authorized. Hyperframes does not remove modelling/rigging work. A raster generated to resemble a source frame is a new approximate asset; it does not establish temporal consistency or editable scene structure. Test a character turn, object interaction and camera move before accepting that route. Do not substitute an all-vector look for a 3D reference and pass it on editability alone.

## Fit one shot before building the film

1. **Shot inventory:** source frame interval, camera action, visible character(s), props, environment, lighting changes, captions and sound. Separate static scenery, moving object, camera, and post effects.
2. **Geometric evidence:** track several fixed landmarks and character head/torso/hands/feet at entrance, action peak and exit. Measure silhouettes, overlap order, horizon and major converging lines. Keep a table of 2D frame coordinates and uncertainty; exact original depth may be unknowable.
3. **Camera blockout:** start with primitive shapes and flat materials. Fit projection, pose and framing before decorative modelling. Perspective changes relative size with depth; orthographic projection does not. Camera translation and focal-length change are different hypotheses; compare near/far landmark movement instead of choosing by feel. Record estimated parameters.
4. **Character system:** separate head/body/limbs/eyes/mouth and reusable pose controls. Reproduce the actual silhouette, proportion and expression language. Keep identity-specific assets explicit. A few circles over a generic background are not an equivalent detailed character scene.
5. **Action and timing:** map key poses/contact events to source frames. Fit paths and pauses; preserve intentional anticipation, overlap and stillness only where observed. Avoid moving camera and every object to imitate a source move that came from one layer. For continuous camera moves, verify landmarks throughout the interval, not only endpoint framing.
6. **Look pass:** compare source light direction, softness, contact shadows, depth falloff, material roughness, outline treatment, palette, texture and exposure. Calibrate one source-matching frame first. Use a consistent colour-management pipeline; retagging HDR as SDR is not grading.
7. **Temporal pass:** check occlusion changes, parallax, intersections, foot/object contact, deformation and blur at original rate. Alpha/rendered intermediates should preserve intended compositing and colour. Determine motion blur using the scene tool and test seek consistency; a single blur filter is not universally equivalent.
8. **Composition pass:** add on-screen script/captions and original or rebuilt sound once. Keep typography in its own editable layer and preserve measured caption switch frames. A caption-only reconstruction does not imply the underlying world was rebuilt.

## Integrate and budget

For a source scene renderer, preserve its native editable file and dependencies; render a short intermediate first and place it as a declared asset in the compositor. Report exactly which controls remain editable in the native scene versus Hyperframes. Browser 3D needs a deterministic frame/seek adapter compatible with the installed runtime; no free-running animation loop or wall-clock state. Test GPU/software support, memory and a backward seek before full production.

Measure pilot render seconds per output frame at the intended complexity and resolution. Estimate full footage cost from measured throughput with startup overhead separated, label it an estimate, and stop before a full low-fidelity batch. If the scene's required fidelity cannot be reached with available assets/tools, report the failed pilot and needed capability rather than producing a long misleading substitute.

## Evidence specific to 3D

Record landmark error in pixels (with canvas size), silhouette/occlusion mistakes, camera-path agreement and temporal artifacts alongside whole-frame image metrics. For reused source footage, isolate reconstructed overlays in a mask or separate render and report their area/time coverage; unchanged footage must not inflate claimed reconstruction quality. If only graphical scenes were tested, state that character animation remains untested. Compare held-out character/camera scenes before claiming the system generalizes across a video series.

Camera reference: [Blender camera manual](https://docs.blender.org/manual/en/latest/render/cameras.html), checked 2026-11-30. The fitting/acceptance procedure is our design synthesis, not a measured reverse-engineering guarantee.
