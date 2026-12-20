# Prompt Theory | portable Codex project

## Prompt Theory Instagram daily minimum

After Instagram launch, plan for at least 3 feed posts plus 1 separate Story every day. Default to 2 Reels and 1 carousel. Review weekly before scaling to 5–7 and eventually 10–15 feed posts per day. Publishing and scheduling require explicit owner approval.

Start with [PLAYBOOK.md](PLAYBOOK.md). Choose your own page or the existing project before using the setup prompt below.
For solo production and variant tracking see PLAYBOOK.md sections 8–10. Run python compare.py 72 after recording metrics.
Extract the entire ZIP. Open the folder named PromptTheory in Codex, the one containing AGENTS.md and build.py. On the new PC, paste the following.

> Read AGENTS.md, planning/STATUS.md and planning/content.csv. Check the package with python build.py verify and report any missing dependencies. Run python build.py check when ready. Set up Kokoro-82M locally with am_michael at 1.05×. Generate and compare a short sample against the existing Michael voice before new production. Configure Python, FFmpeg and browser access where available. Build a reusable voiceover, animation, caption, carousel and video export workflow. Show me the setup results and check which drafts I have already reviewed before proposing new work. Keep the original master intact. Edit and Motion are reference cuts. Do not publish, change accounts or start paid services.

## What to open
- Start with batch01/README.md and batch01/masters for six new narrated videos and prompts.
- archive/PromptTheory-01.mp4 is the original. archive/derivatives holds the two alternate cuts. Keep these separate.
- archive/PromptTheory-Preview.jpg shows covers. archive/check.jpg shows every slide. Each carousel folder contains 01.mp4 and 02.png through 06.png in order. Extras contains copy, captions, sample CSV and HTML, and speaker source.
- assets contains the logo, three raw Michael voice segments, mix.wav, thumbnails, fonts and four reusable animated backplates. No logins, browser cache, TTS model, private analytics or unrelated PC files are included.
- src/content.py supplies carousel wording. cards.py lays out panels. cut.py, speaker.py, dashboard_gen.py and motion.py render the demos. intro.py and finish.sh assemble the master. reels.py recreates the two reference edits. preview.py builds contact sheets. The dashboard renderer uses embedded values and regenerates sales.csv. The standalone HTML has its own embedded data. Keep them aligned when editing.

## Setup
Viewing the archive requires no Python. Use Python 3.10+ with Pillow, FFmpeg with libx264, and ffprobe for rendering. Linux Mint or Ubuntu under WSL is the closest match. The original assembly uses Bash. Use python3 instead of python if necessary. From this folder, in a Linux shell, install missing dependencies as appropriate.

```sh
sudo apt install python3-venv ffmpeg fonts-urw-base35
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python build.py verify
python build.py check
```

The source environment used Pillow 10.2 and FFmpeg 6.1.1. Nimbus Sans Bold is preferred. Bundled Liberation Sans is a fallback that can change line breaks. Check previews before use. The checksum manifest covers the original transfer, so verify before editing. Intentional edits change checksums.

## Render options
Run from this folder. Only build/ is generated. Back up any new work there before rebuilding. Use a fresh build folder for a clean run.

- python build.py cards regenerates all four carousels from the included animated backplates, including build/check.jpg and build/pt. Extras generated here are prompt texts. Original handouts are in archive/carousels/Extras.
- python build.py art regenerates the cover animations from code and three source clips. Follow with cards. This takes longer.
- python build.py original recreates the 45.5-second master and its audio mix with Bash.
- python build.py derivatives rebuilds the reference cuts using mix.wav. It does not produce new scripts or voices.

Store new projects in separate numbered folders and back them up. Use a private repository for source if desired and separate storage for heavy exports. The ZIP is a snapshot and does not sync between computers.

## Local narration and browser setup for Codex
These are setup instructions for the destination PC. The voice model and browser sessions travel separately from the ZIP.

1. Check platform, free space, Python and FFmpeg including ffprobe and libx264. Run the checks above. Keep the existing Pillow workflow functional.
2. In an isolated local environment, install a compatible Kokoro runtime and its language dependencies. Retrieve Kokoro-82M weights and the US English am_michael voice from the original model publisher. Record source, versions, paths and rights information. Keep binaries and caches outside the project. Confirm it can synthesize a second sentence offline.
3. Render a short new WAV such as “Watch the chart change when we filter by channel. June wins overall, but April wins in retail.” Set speed to 1.05 once. The original finish.sh applies a 1.05 audio tempo adjustment, so bypass that adjustment for pre-sped narration. Compare voice, pace, pronunciation, pauses and clipping with the Michael reference and the finished master. Supply the sample for listening if local audio review is unavailable.
4. Check browser integration with a public page. If available, verify playback, seeking and visible captions on a public reference. Leave sign-in to the owner. Report browser limitations independently from rendering and audio checks.
5. Document one repeatable command for each production stage, with clear inputs and outputs, and test a short end-to-end preview in scratch. Include subtitle timing, audio mix, contact sheet, carousel generation and MP4 validation. Keep new renders separate until reviewed.
