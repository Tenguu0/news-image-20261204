# The World in One Page — Friday 4 December 2026

[![make.fun competition](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/bounty/Tenguu0/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/bounty/Tenguu0/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

Sum up 4 December's world news in one image. `main.py` copies the
built image (`entry.png`) to `/output/entry.png`. The image is drawn
by `build.py` (Pillow, flat procedural pictograms, no network, no
randomness, no clock) from the researched news of Friday 4 December
2026 — see `NEWS.md` for the story list and sources.

## The image

"The Daily Globe" — front page, 16 stories across 10+ regions:

- **Lead:** blast at Russia's Sarov nuclear research centre kills 5,
  no radiation leak (AP, confirmed).
- **Also:** Papua unrest toll 62; Bitcoin flash crash -14% to $45,417;
  Kremlin's fake Burnham–Macron transcript exposed; Houthi strike
  kills Syria's navy chief; Gaza stabilisation force "within a month";
  Edmundo Gonzalez returns to Venezuela; Senate grills Nvidia's Huang;
  Trump signs 63 pardons; California storm kills 3; India hikes its
  rate to 6%; Kim heads home from China; Duterte testifies; Nepal's
  flood dead named; Sydney bakes at 39C; UN urges human control of
  nuclear weapons as AI spreads.
- **Extras:** markets strip (S&P 500 -1.5%, Nasdaq -2.4%, Bitcoin
  -13.9%), a UTC timeline, a MEANWHILE strip, a DATE CHECK box that
  excludes non-day items (China tunnel fire 5 Dec, Gambia vote 5 Dec,
  US jobless claims 3 Dec), and per-story CONFIRMED / REPORTED tags
  with sources.

1024x1024 PNG, 159,186 bytes. Deterministic: both runs write identical
bytes (verified by sha256).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png
```

## Files

- `main.py` — the entry program (copies `entry.png`).
- `entry.png` — the submitted image (variant A, front page).
- `build.py` — draws the three variants into `variants/`.
- `NEWS.md` — researched stories, sources, tags, exclusions.
- `DESIGN.md` — variant descriptions and the grading rubric.
- `VARIANTS.md` — variant comparison and scores.

## License

MIT — see `LICENSE`.
