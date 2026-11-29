# Internal jury — news-image-20261129, final v1 (STYLE=1)

Panel (frozen, playbook §11.1): 3 independent jurors, same image, same
prompt (`/tmp/ni29-jury/jury-prompt.txt` — 6-line format, "treat 29 Nov
2026 as a real past day"). Scores are RAW, uncalibrated, diagnostic only
— NOT a submit/hold gate.

- **J1 — model `nvidia/nemotron-3.5-super-vl:free`, route Kilo gateway
  (`~/workspace/kilo-vision.sh`, base64 inline), prompt jury-prompt.
  GAGAL (format), 3 attempts:** returned a reasoning tail only, no
  formatted verdict, on all 3 attempts (max_tokens 1024, 1024, 2048).
  Its reasoning correctly read the masthead, the 3 big cards, the KPI
  strip and the date-check box, but misread figures at small scale
  ("36.7m voters" for 38.7m, "10 / 118" for 10 / 110, "TAIPEI" as
  "KYIV", "Khasab" as "Qeshm island", cooling towers as a "mushroom
  cloud", tennis court as a "football pitch") — OCR noise of this model
  at 1024px. NOT averaged in, NOT replaced by human judgement
  (playbook §11.1).
- **J2 — model `nvidia/nemotron-3.5-super-vl:free`, route Kilo gateway,
  pairwise side-by-side sheets (v1 left vs v2/v3/v4/v5/v6 right), same
  3-line pick prompt. GAGAL (format), 5/5 pairs:** reasoning tail only,
  no PICK line, on every pair. Directional signal only: on v1 vs v4 its
  reasoning noted the light page is "cleaner, brighter, sharper" and
  the dark page's small body text "looks fainter" — consistent with the
  winner pattern (0/7 winners use a dark page). NOT averaged in, NOT
  replaced by human judgement.
- **J3 — model `gemini-3.5-flash-lite`, route Gemini API
  (`generativelanguage.googleapis.com`, inline image via
  `/tmp/ni29-jury/jury3.py`), same prompt. Three runs on v1:**
  - Run 1 (pre pin-fix): TOTAL **81**: Faithfulness 25/30, Coverage
    20/25, Clarity 16/20, Visual 12/15, Evidence 8/10. Weakest: Visual
    (map pins overlap in Europe) & Clarity (bottom list small).
    Usage: 1,324 prompt / 176 completion / 1,500 total tokens.
  - Run 2 (post pin-fix): TOTAL **70**: Faithfulness 18/30, Coverage
    20/25, Clarity 14/20, Visual 12/15, Evidence 6/10. The juror
    misread the DATE CHECK box as listing included stories ("reveals
    several stories are from prior weeks") — the box lists stories
    deliberately LEFT OUT, exactly as the winners do — and claimed the
    footer "dissolves into overlapping glitch text". The footer overlap
    was REAL at that point (WATCH items bled past the date-check box
    into the footer) and was fixed after this run; see AUDIT.md.
    Usage: 1,324 prompt / 220 completion / 1,544 total tokens.
  - Run 3 (final image, overflow fixed): TOTAL **86**: Faithfulness
    25/30, Coverage 20/25, Clarity 18/20, Visual 14/15, Evidence 9/10.
    Weakest: Coverage (dense list 14–40) & Faithfulness (Spain's exact
    vote outcome is "speculative projection" — the entry reports polls,
    not a result, and labels the vote ONGOING).
    Usage: 1,324 prompt / 171 completion / 1,495 total tokens.

Valid juror totals: 81, 70, 86 (same juror, three runs). Mean: **79.0**.
Spread 16 points on the same image is the panel variance playbook
§11.1 warns about — scores are diagnostic only. Weakest dimension
across runs: Coverage & Clarity (density of the 40-story formula) —
accepted, because the winners' pages are equally dense and the formula
demands it. No dimension scored below 12/15 (Visual) or 14/20 (Clarity)
by the valid juror.
