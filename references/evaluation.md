# Evidence and acceptance

## Agree tolerances from the task

For reconstruction, source dimensions and rational fps should match unless a delivery constraint explicitly changes them. Target frame-exact cut/reveal timing; identify every remaining frame discrepancy. Measure text bounds, line breaks, crop, motion, colour and sound events on selected corresponding frames. Choose visual/loudness tolerances based on the reference and permitted substitution, not an invented universal “95% similar.” A substituted font or track can be professionally good and still make exact fidelity partial.

For adaptation, compare recurring layout/type/motion rules and comparable beats with the recorded time map. Do not mark duration/content differences as defects when they were requested. A high global image score can hide a wrong headline or missing final beat; per-region and per-event checks matter.

## Compare the actual export

Use installed Hyperframes snapshot `--against` or diff/measure tools only if supported and their service/account/data use is allowed. In Hyperframes 0.9.80 `snapshot --against` aligns the reference at 0 s, so its reference stills are wrong for an offset window; use `scripts/pair_sheet.py --source-start-frame N` instead. Otherwise extract reference and export frames with FFmpeg and create side-by-side/difference images locally. Match frame index and time base, account for rotation/pixel aspect and colour management, and label comparisons. Do not resize a mismatch away and report its score as exact fidelity.

For a CFR, same-rate pilot starting at candidate frame0, the bundled helper produces per-frame SSIM/PSNR logs and a hash-linked report:

```sh
python3 <skill>/scripts/compare_media.py --source /absolute/reference.mp4 --candidate /absolute/pilot.mp4 --source-start-frame 525 --frames 90 --size 540x960 --reused-reference-regions none --out /absolute/new-comparison
```

Set the actual source start, frame count and explicit common metric canvas. The helper limits comparisons to900frames per invocation, rejects out-of-range inputs and existing outputs, uses verified/reported frame counts (decoded fallback when container counts are unavailable), disables last-frame repetition, and checks actual metric-frame counts. It rebases PTS and converts/scales decoded pictures to bicubic, square-pixel yuv420p. It does not solve VFR alignment, colour-space normalization, different fps, audio quality or semantic equivalence; those require explicit separate checks. A scaled score must remain labelled normalized, and unchanged/copied regions must be disclosed. Identity and altered-image calibrations test metric plumbing, not recreation competence.

Check a stable frame from every scene and dense consecutive frames at every transition, entrance, exit and key sound. Include frames 0, the last valid frame, and joins at N−2..N+2. Inspect both full resolution and delivery viewing size. Watch a rendered excerpt at delivery speed with sound when tools support it. Repeated/random seeking tests determinism; continuous playback tests perceptual timing. Neither alone replaces the other.

**SSIM/PSNR are normalized image-error measurements, never a percentage of the reference duplicated.** A stylized reconstruction with different character identity can look right and score low; a blurry wrong frame can score high. Judge appearance, motion, camera work and editability by eye on pair sheets and transition strips, and quote metrics only as labelled regression numbers. For same-content aligned clips, PSNR/SSIM can track a regression. Record scale/colour/crop/alignment preprocessing and report structural mismatches separately. They are unsuitable as the sole measure for adaptations, replacement music or semantic correctness. Do not use an average score to erase a missing component.

Audio: compare cue onsets, silence, music phrase boundaries, fades/tails, integrated loudness and true peak on the encoded file. If exact reused audio is intended, test synchronization at the beginning/middle/end and decode for errors. If music/SFX are replaced, assess role, spectral density and dynamics separately from waveform identity. The evidence script measures only the first audio stream and only its specified window; analyze the entire final and every intentional output audio stream before final delivery. Claim a hearing check only when sound was actually heard.

## Review matrix in the existing report

| Dimension | Check | Failure consequence |
|---|---|---|
| Source integrity | Rehash original after analysis/build | Changed source: stop and investigate |
| Technical | Dimensions, rate, duration, colour tags, streams, full decode | Broken encode/spec mismatch: breaks |
| Script | Exact words/reveal order or requested new narrative; no unintended commentary | Wrong/missing story beat: breaks |
| Static system | Type, ink bounds, layout, crop, shape, palette, texture | Identify region/frame and repair or disclose |
| Temporal system | Cut frames, paths, easing/holds, overlaps, no pops/blank flashes | Still-image pass alone: unsupported |
| Sound | Cue timing, musical structure, levels, clipping, tails, listening | No hearing capability: perceptual sound unsupported |
| Editability | In a copy of the video folder change one caption, one prop and one camera key; rebuild; snapshot the affected frames; all three changes visible, theme untouched | Flattened promised control: breaks |
| Card freeze | Holdout project theme files match the freeze sha256 | Mismatch: holdout result does not validate that card version |
| Assets | Local references resolve; licenses/credits; substitutions declared | Missing/unusable asset: partial or blocked |
| Fidelity | Side-by-side evidence for hardest sequence and all scenes | No supplied reference: unsupported |

Each row records candidate hash, command/tool, timestamp/frame, evidence path, tolerance, actual result and verdict: **holds**, **partial**, **breaks**, **unsupported**. An independent reviewer can improve scrutiny if authorized; no automatic delegation requirement is added to consumers. A second agent's opinion alone is not proof.

## Representative trials

Use [evals/cases.json](../evals/cases.json) for intake/environment/failure scenarios. Those cases are evaluation inputs and observable criteria, not executed results. For a new job, add its actual pilot and any full recreation evidence to the job report. Compare skill versions on the same inputs, model/harness/settings and budget; keep failed attempts and operator review time. Hold out a second scene/video for a generalization check. Do not infer competency from one easy scene, fixture plumbing or frontmatter validation.
