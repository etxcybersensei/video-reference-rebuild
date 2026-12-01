# Video Reference Rebuild

Turn example videos into reusable **video cards**: style rules, assets and editable code, with each new video's script and timing kept separate.

**Early version. It builds a foundation for a theme; it does not reliably make complete replicas.** Tested on short examples; see [results and limits](BUILD.md).

## Download and use

[Download the skill ZIP](https://github.com/etxcybersensei/video-reference-rebuild/releases/latest/download/video-reference-rebuild.zip).

Unzip it. Give the folder to your coding agent and ask it to read `SKILL.md`. To register it as a skill, copy the folder into the skill directory supported by your agent (for example `~/.codex/skills/video-reference-rebuild` for Codex or `~/.claude/skills/video-reference-rebuild` for Claude Code). Explicit file reading also works without registration; discovery was not tested across all agents.

Try:

> Read this skill's SKILL.md. Learn a reusable theme from these reference videos: [files/links]. I want [a theme card only / a new 20-second video] about [topic], for [YouTube Shorts / another destination]. I use [OS and editor, or "help me choose"]. My budget is [money/time]. Keep it editable and show me a small sample before making the full video.

The agent asks only for missing details, checks your available tools and recommends a suitable production route. It can stop at an untested draft card, or build and test an editable implementation. It asks before spending or choosing material 3D assets. Review the picture, motion and sound before approving a theme.

## What you get

- A theme folder: `CARD.md`, reusable assets, parameters and working implementation built for your references.
- Separate per-video script, scene dressing, timing and sound cues.
- A test render, comparisons and an honest gap report when production is requested.

The downloadable skill includes instructions, measurement helpers and a card template. It **does not include a finished 3D theme, sample videos or a universal video generator**. Your agent creates the implementation for the chosen references and tools.

## Requirements

Use a coding agent with vision, filesystem and command access. Local helpers use Python 3 and FFmpeg/FFprobe; production dependencies depend on the route chosen. Hyperframes/Node/Chromium, Three.js, Blender or an existing editor are candidates, not all mandatory installs. Start with `python3 scripts/preflight.py --project /absolute/project-folder`; it reports capabilities and installs nothing. Python 3.10+ is the development baseline. Linux was tested; other systems need their own smoke test.

## Sources and differences

Studied Hyperframes reversal/matching, rea-video and reel-recipe alongside actual local reconstruction trials. The emphasis here is a transferable theme folder plus editable per-video content, measured checks and user feedback. This is not a benchmark win over those projects, and it does not bundle them. [Source-to-design notes](references/sources.md).

No presenter likeness or voiceover generation by default. Keep original-audio preservation separate from creating new music/SFX. Use source media and assets only within your permissions; no reference footage or soundtrack is distributed here.
