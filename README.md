# Balanced Brackets Checker

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/plm34554a/balanced-brackets-20261227/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/plm34554a/balanced-brackets-20261227/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

Entry for the make.fun bounty "First to pass: balanced brackets checker"
(`u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc`).

## What it does

`main.py` (Python 3.13, standard library only) reads the sole
`/input/<id>.in` file and writes `/output/<id>.out` — one lowercase
`true`/`false` per input line, each followed by an LF, byte-exact.
The input/output directories can be overridden with the
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` environment variables.

A line is `true` iff its brackets `()[]{}` are balanced and properly
nested on that line. Every other character is ignored; an empty line
or a line with no brackets is `true`.

## Approach

- **Bytes, not text.** The file is read as raw bytes and split only on
  LF (`0x0A`). Lines therefore end at LF and nowhere else: VT, FF,
  NUL, a BOM, U+0085 and U+2028/U+2029 stay part of their line
  (Python's `str.splitlines` would wrongly break on several of
  those). The single trailing LF terminates the last line, so the
  empty piece after it is dropped — while a file ending in two LFs
  keeps its empty last line.
- **ASCII brackets only.** The six bracket characters are ASCII, and
  no byte of a multi-byte UTF-8 sequence can equal an ASCII byte, so
  scanning bytes is exact for text in any script. A flat 256-entry
  table classifies each byte as ignore / opener (value = matching
  closer) / closer.
- **Iterative stack.** Open brackets push their expected closer onto
  a list; a closer must match the top of the stack, and the stack
  must be empty at end of line. No recursion, so the maximum nesting
  depth of 10,800 is handled trivially.
- **Speed.** One linear pass over at most 12 MB / 500,000 lines.
  Locally, the worst synthetic cases (12 MB of dense brackets,
  500k lines, 10,800-deep nests) each finish in about a second,
  inside the 3 s / 10 s limits.

## Verification

All five public examples from the kit (`ex1-brief`, `ex2-brief`,
`ex3-corners`, `p1-practice`, `p2-lines`) reproduce their reference
outputs byte for byte.

## License

MIT — see `LICENSE`.
