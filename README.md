# Quote-Aware Column Counter

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/oxrhein/csv-column-counter/rank.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/oxrhein/csv-column-counter/reward.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Entry for the make.fun bounty "First to pass: CSV column count": for each
line of the input file, report how many CSV fields it holds, honoring
quoted commas and escaped (doubled) quotes exactly as the brief's scanner
defines them.

## How it works

`main.py` (Python 3.13, standard library only) reads the single file in
`/input` and writes one decimal field count per line to `/output`.

- Lines end at LF and nowhere else; nothing is stripped, so empty lines
  (one field), blank lines, vertical tabs, form feeds, U+0085/U+2028/U+2029
  and NULs are all ordinary content.
- Work happens on raw bytes: comma, double-quote and LF byte values never
  occur inside a multi-byte UTF-8 sequence, so byte scanning matches the
  character scanner for every script, emoji and byte-order mark.
- A line is split at its double-quotes; the pieces alternate outside /
  inside quotes, and the commas in the outside pieces are counted. An
  escaped pair `""` inside quotes leaves an empty piece between the two
  quotes, which holds no comma on either side, and the two toggles cancel
  — so this equals the brief's scanner, including quotes in the middle of
  a field and quotes never closed.
- `bytes.split` / `bytes.count` run in C, keeping the largest inputs
  (500,000 lines, 12 MB, ~70,000 commas and quotes on one line) far inside
  the time caps.

Verified locally against all five public examples (byte-for-byte) and
against a literal implementation of the brief's scanner on every string
up to length 7 over a 7-symbol alphabet plus 20,000 random lines.
