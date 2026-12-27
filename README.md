[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/lightxa/makefun-u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc-v1/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/lightxa/makefun-u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc-v1/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

# Balanced Brackets, Byte by Byte

Entry for the make.fun bounty "First to pass: balanced brackets checker".
For every line of the input file it writes `true` when the line's brackets
are balanced and `false` otherwise, one answer per line, in order.

## Approach

Only the six ASCII brackets `( ) [ ] { }` count, wherever they stand:
inside quotation marks, after a backslash, or beside any other character.
Everything else is ignored, including angle brackets and look-alike
Unicode brackets. A line ends at an LF and nowhere else, so a vertical
tab, a form feed, U+0085, U+2028 and U+2029 are ordinary characters inside
their line, and an empty last line (two LFs at the end of the file) still
gets its own answer.

The program therefore works on raw bytes and never decodes text. UTF-8
multibyte sequences never contain ASCII bytes, so byte-level scanning
cannot mistake part of a multibyte character for a bracket, and a BOM or
NUL byte is ignored like any other non-bracket. The input is read once and
split on the LF byte only, dropping exactly the empty piece after the
final trailing LF so a genuinely empty last line survives.

Each line is filtered with `bytes.translate`, which deletes every
non-bracket byte at C speed, leaving only bracket bytes for a small
iterative stack loop. The stack stores the closing byte each opener
expects; a closer that does not match the top of the stack (a crossing
such as `([)]`, or a closer with no opener) fails the line at once, and
leftover openers at the end of the line fail it too. The stack is a plain
`bytearray`, so nesting depth is bounded only by the line itself, never by
a recursion limit. All answers are collected and written in a single
write.

## Running

The program takes no arguments. It reads the single `/input/<id>.in` file
and writes `/output/<id>.out` with the same `<id>`:

```sh
python3 -P -s /bot/main.py
```

For local testing, `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` override
the input and output directories when set.

## Public example results

All five public examples from the kit match their reference output byte
for byte (`cmp` clean):

- `ex1-brief` pass
- `ex2-brief` pass
- `ex3-corners` pass
- `p1-practice` pass, about 0.09 s per run locally
- `p2-lines` pass, about 0.65 s per run locally

Extra edge checks also pass: an empty last line, a crossing `([)]`, a lone
closer, brackets inside quotation marks counting, a vertical tab and
U+2028 staying inside their line, nesting 10,800 deep, a line with no
brackets, and a BOM with NUL bytes. A synthetic worst case of about 12 MB
made only of brackets finishes in under 1 s locally.
