# Portable environment and onboarding

## Detect → resolve → smoke → record

`preflight.py` accepts an existing project directory or staging parent. It reports OS/Python, PATH or project-local Node/FFmpeg/FFprobe/Hyperframes, versions, advertised render flags, discovered browser, project-resolvable GSAP, free disk and Linux memory signals. It sets telemetry/update-check opt-outs on its own Hyperframes subprocesses, reads no secrets, runs no installers and never reports a render pass. Overrides: `NODE_BIN`, `FFMPEG_BIN`, `FFPROBE_BIN`, `HYPERFRAMES_BIN`; browser: `HYPERFRAMES_BROWSER_PATH`. Bad explicit overrides fail rather than silently selecting another tool.

Hyperframes' installed help is authoritative; upstream docs may describe features absent locally. Current published CLI documents Node 22 as its minimum. Probe the selected package's actual requirements before installation. Presence of a browser binary is insufficient: test launch, sandbox support, fonts, local media, video decode, audio mux and seeking.

If missing, identify the smallest gap and installation scope. Ordinary project-local dependency setup is within an authorized onboarding request; follow host policy. Do not upgrade an existing working runtime, alter global packages/instructions, download large models, enable a paid account or expose a port merely to inspect a reference. A specific host restriction overrides this guide. If setup needs further authority, present exact package/version, paths, effects and cost before requesting it.

For a new dedicated renderer directory with npm available, resolve a reviewed Hyperframes release and GSAP version from official package metadata, then install the **explicit versions** locally using `npm --prefix /absolute/renderer install --save-exact hyperframes@<reviewed-version> gsap@<reviewed-version>`. The angle-bracket values must be resolved, not executed literally. Keep the resulting package/lockfile. Inspect dependency scripts before enabling their execution. Do not run `npx ...@latest`, upstream `skills update`, `reverse start` or `init` inside an existing agent project as automatic setup; those may add workflows or unrelated changes. Do not invoke `npx` just to check installation: it may fetch packages.

FFmpeg/FFprobe and Chromium must match the chosen platform. Prefer existing tools; when a browser needs provisioning, follow the selected release's browser setup help within the authorized scope. Install required system libraries only with host authority. Use only the credentials authorized for this job. Fonts/scripts/media must be local and licensed. Check disk headroom for source, decoded images, intermediates and export before a full render; many stills can dwarf the MP4.

## Smoke test before claiming compatibility

In a new scratch directory create a 1–2 second, small-canvas composition using local GSAP. Include a text element with explicit initial/final transforms and one locally generated short tone. Use the installed composition/media contract to mux that tone exactly once. This synthetic fixture tests plumbing, not recreation quality.

1. Run installed `lint`/`check` if supported. Snapshot the same moving frame twice, including after a later-frame seek. Compare decoded pixels to test stable seeking.
2. Render one worker, conservative resolution and software/low-memory settings that the installed help accepts, to a nonexistent output path. Avoid concurrent full renders. Use a bounded process timeout; a timeout is a failure, not permission to raise resource limits indefinitely.
3. Probe dimensions, exact rate/duration, stream counts and audio presence; decode the result to detect corrupt frames/audio. Inspect first, moving and last frames. The expected pixel movement and audible track must survive encoding.
4. Record exact executable/version, browser, OS, flags, dependency versions, elapsed time, resource settings and failures in the job report. Log listening separately. Re-test after a material runtime/browser/harness change.

Finite cgroup limits and current usage matter more than nominal machine RAM. An unlimited cgroup is not itself an error; choose a conservative explicit work budget using host availability. If memory is tight, reduce smoke/pilot size, serialize, and stop on pressure; never kill unrelated jobs. Match delivery canvas/rate only after the smoke passes. HDR/alpha/3D-heavy references need their own tests; do not silently flatten or retag them as SDR.

## Harness and OS adapter

| Role | Codex | Claude Code / Pi / other | OS notes |
|---|---|---|---|
| Skill | Read this SKILL.md explicitly while staged; install only if requested in supported discovery home | Same instructions via that harness's supported skill loader or explicit file read | Folder under context is not automatically registered |
| Project authority | Host's actual project instructions | Host's actual instruction/permission mechanism | Do not create a new AGENTS/CLAUDE pair in a consumer project without need |
| Media and scripts | Local process tool, absolute paths | Equivalent local process capability | Python 3.10+; argument arrays; no Bash `cd` assumptions |
| CLI/browser | Discovered executable and installed help | Same contract | Linux: sandbox/libs/cgroups; macOS: installed Chrome/fonts; Windows: verify `.cmd` launcher invocation in its native shell |
| Evidence | Files and supported image/video/audio inspection | Same evidence requirements | Only the current Linux environment has been exercised here |
| Services | Optional discovered connectors | Equivalent authenticated tools | No hardcoded provider/account; ask only for capabilities actually missing |

Native Windows `.cmd` launchers may require shell-specific invocation; if direct subprocess execution fails, the diagnostic remains a failure until adapted and smoke-tested. Do not claim cross-platform validation from this table. Install only in the selected agent's supported skill directory when requested; otherwise read SKILL.md explicitly.
