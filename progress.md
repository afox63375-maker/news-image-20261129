# progress.md — news-image-20261129

Session id: 3df542b0-5885-4218-8a30-8ab2c226fa71 (builder subagent; parent does
commit / bundle / submit — this session did NOT commit, push, bundle or submit).

## Design

Cream 1024x1024 newspaper front page "THE WORLD IN ONE DAY", following the
winning 22 Nov remake pattern in my own code and structure (own 5x7 bitmap
font, own canvas/PNG writer, own scene drawing; no other entry's main.py
was read or copied):

- Navy top bar: title + "45 STORIES · 7 REGIONS · EVERY ONE DATED SUNDAY 29 NOVEMBER 2026"
- Giant date "SUNDAY 29 NOVEMBER 2026" (scale 6), red rule, red lead line (3 leads)
- Stat row: 45 stories / 7 regions / 38.6m Spain voters / 62% Taiwan yes / 5.0 LA quake / 2-2 chess
- Regional count bar: segments sum exactly to bar width (last absorbs rounding)
- Weather strip: 8 story cities, HKO bulletin 06:00 HKT 29 Nov 2026
- 3 large lead scenes (Spain ballot box, Taiwan check + YES, LA quake skyline + sea)
- 10 mini cards in 2 rows of 5, each with a small literal scene
- Dotted numbered world map (lat/lon bands, 64x32, solid pixel-block land)
  with 13 numbered pins; Europe/Middle East cluster pins nudged apart
- Two-column "THE DAY IN BRIEF" (32 stories, 14–45)
- Red-bordered DATE CHECK box naming stale items deliberately excluded
- Sources footer

## Stories

45 verified stories, 7 regions: Asia-Pacific 18, Europe 11, Middle East 4,
Africa 3, North America 2, South America 2, Global 5. Leads: Spain votes
today; Taiwan final count after midnight (KMT 11, DPP 10, nuclear referendum
passes 7.43m–4.56m); LA 5.0 quake. Full list: STORIES.md. Verification
per story (source + date, incl. "reported 29 Nov IST" nuance for Saturday
events first reported in the 29 Nov morning roundups): RESEARCH.md.

## Fix (29 Nov, fix session 580e36cd-48d8-454a-8faf-8fb274da3893 — no commit/bundle/submit; parent owns pipeline)

Parent verification found briefs #37 and #40 failed the date bar: both were
already carried in the 28 Nov edition (Uganda mRNA Ebola trial, first
reported 28 Nov; US disables ship near Iran — CENTCOM confirmed 27 Nov,
reported 28 Nov). Replaced with my own web searches, same regions so the
region counts (Africa 3, Middle East 4) and the region bar are unchanged:
- #37 Africa: "Ruto's Western tour reaches Kakamega (Kenya Digest)" —
  Ruto's 4-day Western Kenya tour (28 Nov–1 Dec) reaches Malava/Khwisero,
  Kakamega County, on Sunday 29 Nov per the published itinerary
  (Kenya Digest; People Daily). A scheduled-today event, same as the Spain
  vote, Davis Cup final, Qatar GP and OPEC+ meeting on this page.
- #40 Middle East: "OPEC+ meets today; targets set to hold (Reuters)" —
  OPEC+ ministers meet online Sun 29 Nov 13:00 GMT; Reuters sources say
  Q1 2027 output targets agreed in principle to hold.
Also checked and rejected as replacements (all 28 Nov or earlier): Botswana
visas (announced 20 Nov), SA AI fund (18 Nov), Mnangagwa–Moyo meeting
(26 Nov), Mashaba mayor (27 Nov), Kiir emergency lift (26 Nov),
Guinea-Bissau postponement (26 Nov), Adebule death (28 Nov), Gaza killing
reported 29 Nov 00:05Z (happened Sat 28 Nov), Yemen ship Marsa Virgo
(28 Nov), Hamas chief's son strike (27 Nov), Lebanon UNIFIL proposal
(27 Nov), Algeria elections (28 Nov), Netflix/BBC licence fee (28 Nov),
Harry meets King (meeting last month; broke late 28 Nov). STORIES.md and
RESEARCH.md updated to match (dropped list carries both removed items
with the reason); only the two BRIEFS lines changed in main.py.

## Render checks (after the fix)

- `MAKEFUN_OUTPUT_DIR` run twice: byte-identical,
  sha256 d7f803db31ca861c4b6f0617ff14b428db44d1026db3fbf01876949726443634
- entry.png: 57,021 bytes (≤ 1,048,576), 1024x1024, all PNG chunk CRCs valid
- Read-only test: main.py copied to chmod-555 dir, `python3 -P -s main.py`
  with output on a writable temp dir — exit 0, identical sha256
- Visual check (full page + 2x crops of the briefs area): #37 and #40 render
  correctly, each wrapping to two lines like neighbouring briefs; no
  overlapping or clipped text anywhere in the briefs columns
- Visual check (full page + 2x crops of every area):
  - FIXED: weather strip overflowed past the right edge (BERLIN cut off) —
    shortened city/condition text ("LA", "CLDY/SHWR/STRM") and gap 18→14
  - FIXED: map pins 5/9 (Riyadh/Lusail) and 7/8 (Bologna/Geneva) overlapped —
    pin radius 8→7 plus PIN_OFF nudges for the two clusters
  - FIXED: quake scene's three floating blue circles read as bubbles —
    replaced with a sea strip + wave lines at the panel bottom
  - No other defects: no clipped/overlapping text anywhere; all scene art
    stays inside its panel (clip enforced); region-bar segments sum exactly

## Files

- main.py — entry program (stdlib only; written in 2 passes: renderer/font/
  primitives/map first, stories/scenes/layout/main second, plus fix edits)
- prompt.txt — one line: `Selesaikan 1persatu`
- README.md — 3 make.fun badge lines for news-image-20261129 + description + Run
- LICENSE — kit starter LICENSE, copied unchanged (MIT, SPDX first line)
- STORIES.md — numbered table 1–45 matching main.py + region counts
- RESEARCH.md — per-story verification notes, weather/market sources, dropped items
- progress.md — this file
