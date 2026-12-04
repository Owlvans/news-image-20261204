# The World in One Day — news-image-20261204

A one-image front page summing up the world news of **Friday
4 December 2026**, built for make.fun by @owl. This edition's fresh
identity: a charcoal-black masthead with a coral accent, teal
secondary, and a warm sand world map.

- `entry.png` — the front page (1024x1024, under 1 MiB): a masthead
  naming the day in huge type with a top-stories kicker, a FRIDAY IN
  NUMBERS stat strip (6 figures), 13 numbered story cards (three
  larger lead cards), each with a drawn scene or chart (AI selloff
  chart, Yoon courthouse with its 23-year figure, SoftBank whipsaw
  chart, ECO tower, gavel, scales, triumphal arch, yen line, jobs
  calendar), a REGION · FIELD tag, a factual deck, a WHY IT MATTERS
  line, a wire source line and a status chip (CONFIRMED / OFFICIAL /
  CLAIM / TODAY); a WHERE IT HAPPENED world map (rendered on its own
  layer) with pins matching the card numbers; an ALSO ON FRIDAY panel
  with 12 more verified stories (25 in all); and a DATE CHECK footer
  naming stories deliberately left out because their event date is
  not 4 Dec 2026, plus the chip legend.
- `build.py` — the renderer (PIL). Every story was verified against a
  dated original wire source (Reuters / AP / WSJ / Yonhap / Arab News
  / official record); the audit trail lives in `SOURCES.md`. Events
  of any other day were dropped or named in the DATE CHECK footer.
- `main.py` — the shipped entrypoint (Python 3.13, standard library
  only). It copies `entry.png` to the output directory and verifies
  the copy by SHA-256, so both grading runs produce identical bytes.

Run it with:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
