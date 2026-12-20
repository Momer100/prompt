# Batch 01 • 19 December 2026
All six narrated videos are included for testing. The owner saw Speaker, Gears and Quiz and questioned their hooks. None are published. Instagram Business setup confirmed with Education category hidden and no personal contact details. Instagram first, with TikTok and Shorts planned. December 20 is a possible start, not permission to post. Use masters/Prompts.txt for captions.

## Hook tests
Quiet Fortune and DevaTalks both frame an editing trend around a missing practical step. See planning/STATUS.md for reference links. Test the following alternatives with newly recorded openings. Preserve the current masters and compare first-three-second retention, watch time and saves per 1,000 reached at equal ages on each platform.
- Speaker. Open mid-separation. “This speaker comes apart in six seconds. Here’s the code behind it.”
- Quiz. Show the answer and highlight its source. “Make AI prove every quiz answer with a line from your notes.”
- Gears. Keep the prediction question. Bring the two colored markers into focus, then show the AI prompt immediately after the reveal.

## Optional rebuild
Use Linux with the original font packages fonts-urw-base35 and fonts-dejavu-core plus Python, Pillow and FFmpeg. Run from a fresh scratch directory inside batch01, for example after mkdir scratch and cd scratch. Commands write silent intermediates here and narrated copies in exports. The voice files are fresh Michael takes at 1x. The mixer applies 1.05x once. Retiming is required if the script changes.

    python ../source/make.py Gears
    python ../source/make.py Speaker
    python ../source/gen.py Quiz Calendar
    python ../source/rev.py 1
    python ../source/rev.py 0
    python ../source/mix.py
