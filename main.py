"""Balanced brackets checker.

Reads the single ``<id>.in`` file from the input directory and writes
``<id>.out`` to the output directory: one lowercase ``true``/``false``
line (LF-terminated) per input line.

Rules implemented exactly as specified:
  * A line ends at an LF byte (0x0A) and nowhere else.  Every other
    byte -- vertical tab, form feed, U+0085/U+2028/U+2029 (as UTF-8
    bytes), NUL, a byte-order mark, spaces -- is ordinary line content.
    Splitting the raw bytes on b"\\n" therefore preserves empty lines
    anywhere, including a final empty line (file ending in two LFs).
  * Only the six ASCII bytes ( ) [ ] { } count, wherever they stand:
    inside quotes, after a backslash, in comments/tags, next to angle
    brackets or look-alike Unicode brackets.  All other characters are
    ignored entirely.
  * A line is balanced iff every opener is closed by the matching kind
    later on the same line and closers come in reverse opening order.
    A closer with nothing matching open, an opener left open, or
    crossed kinds such as ([)] make the line unbalanced.  A line with
    no brackets (including the empty line) is balanced.

Method: work on raw bytes, never decode text (so no Unicode line
splitting, no BOM handling, no normalisation can interfere).  For each
line, bytes.translate deletes every non-bracket byte in C, leaving
only the bracket subsequence; a bytearray stack of expected closers
then checks nesting in one left-to-right pass.  This is O(n) time,
O(depth) extra memory, iterative (10,800-deep nests are trivial), and
deterministic.  Output is accumulated and written in a single write.
"""

import os

# Every byte value except the six bracket bytes, for translate-delete.
_NON_BRACKETS = bytes(
    b for b in range(256) if b not in b"()[]{}"
)

# Opener byte -> the closer byte it demands; 0 for every closer byte.
# ( -> )  [ -> ]  { -> }
_CLOSER_TABLE = [0] * 256
_CLOSER_TABLE[0x28] = 0x29
_CLOSER_TABLE[0x5B] = 0x5D
_CLOSER_TABLE[0x7B] = 0x7D


def is_balanced(line: bytes) -> bool:
    """True iff the brackets in one raw line are balanced and nested."""
    brackets = line.translate(None, delete=_NON_BRACKETS)
    stack = bytearray()  # expected closers, innermost last
    push = stack.append
    pop = stack.pop
    table = _CLOSER_TABLE
    for byte in brackets:
        expected = table[byte]
        if expected:
            push(expected)
        else:
            # A closer must match the innermost open bracket exactly;
            # a mismatch is crossed kinds, an empty stack is a stray
            # closer.  Either way the line is unbalanced for good, so
            # there is no need to scan the rest of it.
            try:
                if pop() != byte:
                    return False
            except IndexError:
                return False
    return not stack


def solve(data: bytes) -> bytes:
    """Map raw input-file bytes to raw output-file bytes."""
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The split artefact after the final LF is not a line; every
        # real line (including a final empty one, from a trailing
        # double LF) is kept.
        lines.pop()
    out = [b"true\n" if is_balanced(line) else b"false\n" for line in lines]
    return b"".join(out)


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(name for name in os.listdir(input_dir)
                   if name.endswith(".in"))
    if not names:
        return
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    os.makedirs(output_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(output_dir, out_name), "wb") as handle:
        handle.write(solve(data))


if __name__ == "__main__":
    main()
