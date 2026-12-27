#!/usr/bin/env python3
"""Balanced brackets checker.

Reads the single /input/<id>.in file and writes /output/<id>.out with one
line per input line: "true" when the line's brackets are balanced, else
"false". Only the six ASCII brackets ( ) [ ] { } count, wherever they
stand; every other character is ignored. A line ends at an LF and nowhere
else.

Working on raw bytes is exact here: the six brackets are ASCII, and UTF-8
multibyte sequences never contain ASCII bytes, so look-alike Unicode
brackets, a BOM, NUL, vertical tab, form feed, U+0085, U+2028 and U+2029
are all ignored automatically, and no decoding can fail or shift a line
boundary.
"""

import os

# Every byte except the six brackets, deleted by bytes.translate at C speed
# so the Python loop below only ever touches bracket bytes.
_DELETE = bytes(b for b in range(256) if b not in b"()[]{}")

_TRUE = b"true\n"
_FALSE = b"false\n"


def line_is_balanced(line: bytes) -> bool:
    """True when the brackets in one line pair up in reverse order."""
    brackets = line.translate(None, _DELETE)
    if len(brackets) % 2:
        # Every opener needs exactly one closer, so a balanced line
        # always has an even bracket count; an odd count is hopeless
        # and can be rejected without running the stack loop at all.
        return False
    stack = bytearray()  # expected closing byte for each open bracket
    append = stack.append
    pop = stack.pop
    for c in brackets:
        if c == 40:  # (
            append(41)  # )
        elif c == 91:  # [
            append(93)  # ]
        elif c == 123:  # {
            append(125)  # }
        elif stack and stack[-1] == c:
            pop()
        else:
            # A closer with no opener, or one crossing an opener of a
            # different kind such as ([)]: the line can never recover.
            return False
    return not stack


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = sorted(name for name in os.listdir(input_dir) if name.endswith(".in"))
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()

    if data:
        lines = data.split(b"\n")
        if data.endswith(b"\n"):
            # The file ends with one trailing LF. Splitting leaves one
            # empty piece after it that is not a line; dropping exactly
            # that piece keeps a genuinely empty last line, which shows
            # up as two LFs at the end of the file.
            lines.pop()
    else:
        lines = []

    out = [_TRUE if line_is_balanced(line) else _FALSE for line in lines]

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name[:-3] + ".out"), "wb") as handle:
        handle.write(b"".join(out))


if __name__ == "__main__":
    main()
