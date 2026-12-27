#!/usr/bin/env python3
"""Balanced brackets checker (make.fun program/v1).

Reads the sole <id>.in file from the input directory and writes
<id>.out to the output directory: one lowercase true/false per
input line, each followed by LF.

Line rule: a line ends at LF (0x0A) and nowhere else. The file is
split on LF bytes only, so VT, FF, NUL, BOM, U+0085, U+2028/29 and
every other character stay part of their line. The file ends with
exactly one trailing LF terminating the last line, so splitting
yields one final empty piece after that LF, which is dropped; a
file ending in two LFs therefore keeps an empty last line.

Only the six ASCII bracket bytes ( ) [ ] { } count; all other bytes
(including multi-byte UTF-8 sequences, which never contain those
byte values) are ignored. A line is balanced iff every opener is
closed by its matching kind later on the same line, in reverse
order of opening. Checked with an explicit iterative stack, so
nesting depth (up to 10800) is no problem.
"""

import os
import sys

# Per-byte classification table, indexed by byte value:
#   0          -> not a bracket, ignore
#   positive   -> opener; the value is its matching closer byte
#   negative   -> closer; the value is the negated closer byte
# A flat list lookup is measurably faster than dict/set membership
# when scanning up to 12 MB byte by byte.
_KIND = [0] * 256
for _opener, _closer in ((0x28, 0x29), (0x5B, 0x5D), (0x7B, 0x7D)):
    _KIND[_opener] = _closer  # ( ) [ ] { }
    _KIND[_closer] = -_closer
del _opener, _closer

TRUE = b"true\n"
FALSE = b"false\n"


def line_is_balanced(line: bytes) -> bool:
    """True iff the brackets in one line are balanced and nested."""
    stack = []  # expected closing byte for each open bracket
    push = stack.append
    pop = stack.pop
    kind = _KIND
    for byte in line:
        action = kind[byte]
        if action > 0:
            push(action)
        elif action < 0:
            if not stack or pop() != byte:
                return False
    return not stack


def solve(data: bytes) -> bytes:
    """Map the whole input file's bytes to the output file's bytes."""
    lines = data.split(b"\n")
    # The file's final LF terminates the last line; the empty piece
    # after it is not a line. (If data were empty, lines == [b""],
    # which we treat as one empty line -> "true".)
    if lines and lines[-1] == b"" and data.endswith(b"\n"):
        lines.pop()
    out = [TRUE if line_is_balanced(line) else FALSE for line in lines]
    return b"".join(out)


def main() -> int:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    in_name = None
    for name in os.listdir(input_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        return 1

    with open(os.path.join(input_dir, in_name), "rb") as fh:
        data = fh.read()

    result = solve(data)

    os.makedirs(output_dir, exist_ok=True)
    out_name = in_name[: -len(".in")] + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as fh:
        fh.write(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
