"""Quote-Aware Column Counter.

For each line of the single input file, report how many CSV fields the
line holds under the brief's scanner:

- A double-quote toggles the in-quotes flag, except that a double-quote
  immediately followed by another double-quote while inside quotes
  consumes both as one literal quote and leaves the flag on.
- A comma while the flag is off ends the current field.
- The field count of a line is one more than its outside-quote commas,
  so an empty line has one field.
- A line ends at an LF and nowhere else; the flag resets every line.

Method: work on raw bytes. The only significant characters are the
comma (0x2C), the double-quote (0x22) and the LF (0x0A); none of those
byte values can occur inside a multi-byte UTF-8 sequence, so byte
scanning gives exactly the character scanner's answer for every
script, emoji, byte-order mark and NUL.

Splitting a line at its double-quotes cuts it into pieces that
alternate outside / inside / outside ... under plain toggling. The
escaped pair "" inside quotes is the one place plain toggling and the
brief's scanner walk differently, but there the piece between the two
quotes is empty: it holds no comma whichever side it is counted on,
and the two toggles cancel, so every later piece lands on the same
side in both walks. Counting the commas in the even (outside) pieces
therefore equals the scanner's outside-quote comma count.

bytes.split and bytes.count run in C, which keeps the largest files
(500,000 lines, 12,000,000 bytes, lines with ~70,000 commas and
~70,000 double-quotes) far inside the time caps. The per-line loop
lives in a function, not at module top level, for speed.
"""

import os

COMMA = b","
QUOTE = b'"'
LF = b"\n"


def field_count(line):
    """Fields in one line (no LF): 1 + commas outside quoted sections."""
    if QUOTE not in line:
        return line.count(COMMA) + 1
    pieces = line.split(QUOTE)
    outside_commas = 0
    # Even-indexed pieces are outside quotes; odd ones are inside.
    for index in range(0, len(pieces), 2):
        outside_commas += pieces[index].count(COMMA)
    return outside_commas + 1


def solve(data):
    """Whole input file bytes -> whole output file bytes.

    Lines are separated by single LFs with one trailing LF at the end
    of the file, so splitting on LF leaves a final empty piece after
    that last LF which is not a line and is dropped. An empty last
    line ends in two LFs and survives as an empty piece before it.
    Nothing is stripped: spaces, vertical tabs, form feeds, U+0085,
    U+2028, U+2029 and NULs are ordinary line content.
    """
    if not data:
        return b""
    lines = data.split(LF)
    if lines[-1] == b"":
        lines.pop()
    count = field_count  # local binding: this loop runs 500,000 times
    answers = [str(count(line)) for line in lines]
    return ("\n".join(answers) + "\n").encode("ascii")


def main():
    names = sorted(os.listdir("/input"))
    name = names[0]
    with open(os.path.join("/input", name), "rb") as handle:
        data = handle.read()
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "wb") as handle:
        handle.write(solve(data))


if __name__ == "__main__":
    main()
