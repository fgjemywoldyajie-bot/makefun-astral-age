# Astral Age Sprint: One Minute of Star Magic

[![make.fun](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/fgjemywoldyajie-bot/makefun-astral-age/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/fgjemywoldyajie-bot/makefun-astral-age/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

make.fun bounty entry for @jemy-woldy-ajie.

- Competition: [Bounty page](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
- Prize: $2.00 — deadline 2026-12-11T02:00:00Z
- Video: `astral.mp4` — 30 s, vertical 720x1280, 10 fps, H.264 + AAC synth pad.
  Every frame was drawn with PIL by `gen_video.py` (seeded starfield, nebula,
  chrome geometry, glowing sigil, hooded traveller silhouette, title cards);
  the audio is a synthesized sine-chord pad. All characters, visuals and audio
  are original; no borrowed clips, art, music or logos.
- Program: `main.py` (Python 3.13, stdlib only, no network) copies `astral.mp4`
  to `/output/entry.mp4` and prints its path.
- License: MIT (OSI-approved), see LICENSE.

Run locally: `OUTPUT_DIR=./out python3 main.py` (then `ffprobe out/entry.mp4`).
Regenerate the video: `python3 gen_video.py` (needs PIL + ffmpeg on the build machine only).
