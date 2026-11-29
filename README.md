[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Syanin29/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Syanin29/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# Sunday 29 November 2026 — 40 stories, 7 regions, 13 drawn scenes

A program that draws one newspaper front page (1024x1024 PNG, stdlib only)
summing up the world's news of Sunday 29 November 2026.

## What the picture holds (the rank-1 formula, 10 traits)

1. **13 drawn story scenes** (3 large + 10 small), each with number,
   headline, 1–2 lines of body, named source and a status label.
2. **Title** = date + story count + regions + headline lead:
   "Sunday 29 November 2026 — 40 stories, 7 regions, a UTC timeline,
   map and date check — Spain votes today · Taiwan votes nuclear back ·
   Gulf war widens at Hormuz".
3. **KPI strip "BY THE NUMBERS"**: 38.7M voters in Spain · 7,434,677
   Taiwan yes votes · 113 drones at Kyiv · 10 / 110 Kunar blast ·
   M5.0 LA quake · 1,246 drones Russia says it downed.
4. **Region tabs with counts**: Europe 10 · Middle East 8 · Asia-Pacific 6 ·
   Americas 8 · Africa 3 · Oceania 2 · World 3.
5. **UTC timeline**: SAT 17:30 LA quake · 00:20 Taipei count · OVERNIGHT
   Kyiv 113 drones · 09:00 CET Spain polls open · 13:00 Vienna OPEC+.
6. **World map with pins 1–13** + "ALSO ON SUNDAY 29 NOVEMBER — 27 MORE
   STORIES", every story sourced.
7. **DATE CHECK box**: last week's news deliberately excluded (26 Nov
   Hormuz blasts, 19 Nov Myanmar ruling, COP30 close, Thanksgiving storm)
   + a correction (113 vs 1,246 drones) + WHAT TO WATCH ON MONDAY.
8. **HOW SURE legend**: ONGOING / REPORTED / CLAIM / OFFICIAL on every card.
9. **Zero dead space**: every pixel carries information; no photo banner.
10. **Submit in the last 25% of the window** (30 Nov ~14:00 → 1 Des 08:00
    WITA), not in the first hours.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py        # writes out/entry.png
STYLE=2 MAKEFUN_OUTPUT_DIR=out python3 main.py  # variant 2 (white teal)
```

Styles: 1 cream classic (final), 2 white teal, 3 sepia blue, 4 dark navy,
5 cream compact, 6 white compact. All six renders live in `variants/vN/`.

`main.py` is stdlib only (os, struct, sys, zlib) plus the story data in
`stories.py`. It draws with a hand-written 5x7 bitmap font and encodes the
PNG itself, so two runs write identical bytes with no network and no Pillow.

## Files

- `main.py` — drawing engine, scenes, layout, PNG encoder
- `stories.py` — the 40 verified stories + KPI + timeline + date check
- `variants/v1/entry.png` — the final image (STYLE=1)
- `variants/v2..v6/entry.png` — the other five variants
- `AUDIT.md` — winner-pattern research, eye audit, fixes
- `JUDGE.md` — internal jury (diagnostic only)
- `NEWS-SOURCES.md` — per-story sources and verification notes
- `grader-test.log` — grader-condition test (2x, nobody, root-owned /output)
