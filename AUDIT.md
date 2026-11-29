# AUDIT — news-image-20261129

## Winner pattern (live leaderboard, 29 Nov 08:40 WITA)

Dev top-10 (all ~982k–986k in a compressed dev field of 552 standings):
#1 gime22 986,566 "Sunday, 29 November 2026 — The World in One Day"
(334,983 bytes); #2 teloz 984,432 "Constant Lever"; #3 tujuhenam5
984,103 "The World in One Day — Sunday 29 November 2026". Directly
viewed the #1, #2 and #3 artefacts: #1 is a cream-paper front page with
3 big drawn cards + 10 small drawn cards, KPI strip, region tabs with
counts, UTC timeline, pin map 1–13, date-check box and HOW SURE legend —
the 10-trait rank-1 formula exactly (35 stories). #3 is the same formula
with 11 drawn cards + a numbers column (30 stories). #2 is a simpler
front page (15 stories, one big SPAIN VOTES hero) yet still dev #2 —
proof the dev field is compressed and the final Swiss rounds, not the
dev score, decide. This entry follows the #1/#3 formula with 40 stories
(in the winners' 29–45 band) and the same lead stories (Spain votes,
Taiwan nuclear + KMT 11, Kunar blast, Hormuz, LA quake). Deliberate
difference: Kunar toll "10 killed, 110 hurt" (Reuters/AP wire consensus)
instead of the leaders' "10 killed" with no hurt figure; the figure is
labelled REPORTED from the wire consensus, and the 1,246 figure is
labelled CLAIM with a correction in the date-check box.

## Variant selection (6 variants, same story data)

- v1 cream classic > v2 white teal: winners are cream paper, not cold white.
- v1 > v3 sepia blue: sepia reads darker, less newspaper-like.
- v1 > v4 dark navy: dark background is off-genre for this bounty (0/7
  winners observed use a dark page); Kilo's pairwise reasoning also
  noted the dark variant's small body text looks fainter.
- v1 > v5 cream compact / v6 white compact: compact squeezes the small
  cards and the ALSO rows; classic spacing keeps headlines and bodies clear.
- Kilo pairwise (J2) returned no formatted verdict on any of the 5 pairs
  (reasoning tail only, 5/5) — see JUDGE.md. Selection therefore rests on
  the winner-pattern evidence above + J3's score of v1 + the eye audit.
- FINAL: v1 (STYLE=1, the default).

## P4 — eye audit of the final (v1), 5 lines

1. Subject recognised in <1 second? YES — date masthead + 3 big drawn
   cards (tanker, ballot box, cooling towers) read at once as a news
   front page.
2. Texture? YES — every scene has a sky gradient plus layered shapes
   (buildings, figures, waves, explosions); no flat untextured field.
3. Shine/highlight? PARTIAL — suns and explosion bursts give bright focal
   points in the scenes; no photographic gloss, but the winners are drawn
   vector scenes too, not photos.
4. Empty space? NONE — every section carries information; the map's ocean
   is the only open area and it carries the numbered pins.
5. Text/icons without defects? YES — after fixes, no overlaps (footer
   overlap fixed, timeline single-line, status chips sized to the text,
   map pins de-collided); pins 1–13 are legible and match the card numbers.

## Fixes applied after the first render

- Font bit order was top-bit-first; glyphs rendered upside-down. Fixed to
  bit-0 = top row (classic 5x7 convention) and re-rendered.
- Subhead truncated past the right edge → shortened to fit one line.
- Timeline cells collided → one short line per cell (time + place + text).
- Card 3 headline truncated with "..." → shortened headline.
- KPI labels wrapped with a lone word → shortened to single lines.
- Status chips clipped bold text → chip width now uses text_width().
- ALSO items 19/26 overflowed their column → shortened.
- Map pins overlapped in the Europe cluster → Vienna/Krasnodar offset
  with leader lines, pin radius 6 → 5.
- Date-check content overflowed its box into the footer (WATCH items
  bled over the sources lines) → fit-guard in code (assert) + ALSO rows
  13 → 12px + one fewer exclusion + one fewer WATCH item; re-rendered
  and re-checked clean.
- Ballot-box scene read as a table → bigger box, ballot half-inserted.
- Nuclear cooling towers were flat white → grey edge lines added.
- Quake "M5.0" label sat on the seismograph line → moved to bottom-left.

## Checks

- Determinism: 2 runs byte-identical (see grader test below).
- Size: 55,532 bytes, 1024x1024, under the 1 MiB cap.
- Grader-condition test (nobody, /output owned by root mode 777): 2x,
  exit 0 + byte-identical — see `grader-test.log`.
- Final sha256 (variants/v1/entry.png):
  `ee106e939bb541a41bb4b520567a3513c643cc690c12d82828583df75e872812`
- Internal jury (diagnostic only, raw scores): J1 Kilo super-vl GAGAL
  (format, 3 attempts), J2 Kilo pairwise GAGAL (no verdict, 5 pairs),
  J3 Gemini 3.5-flash-lite 81 / 70 / 86 (mean 79.0) on v1. See `JUDGE.md`.
