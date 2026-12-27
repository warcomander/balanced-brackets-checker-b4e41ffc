"""Self-contained tests for main.py: python3 tests.py

Cross-checks the entry against two independent references
(neighbouring-pair removal and recursive descent) on every bracket
string up to length 7, randomised mutated lines, and the line
semantics that are easy to get wrong (empty lines, LF-only splitting,
quotes/backslashes/comments, angle and look-alike brackets).
"""

import itertools
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main as entry


def ref_pair_removal(line: bytes) -> bool:
    s = bytes(c for c in line if c in b"()[]{}")
    while True:
        t = s.replace(b"()", b"").replace(b"[]", b"").replace(b"{}", b"")
        if t == s:
            return t == b""
        s = t


def ref_recursive(line: bytes) -> bool:
    s = [chr(c) for c in line if c in b"()[]{}"]
    pos = 0

    def parse(closer):
        nonlocal pos
        while pos < len(s):
            c = s[pos]
            if c in "([{":
                pos += 1
                if not parse({"(": ")", "[": "]", "{": "}"}[c]):
                    return False
            elif c == closer:
                pos += 1
                return True
            else:
                return False
        return closer is None

    return parse(None) and pos == len(s)


def check(line: bytes) -> None:
    got = entry.is_balanced(line)
    assert got == ref_pair_removal(line) == ref_recursive(line), line


def main() -> None:
    n = 0
    for length in range(8):
        for tup in itertools.product(b"()[]{}", repeat=length):
            check(bytes(tup))
            n += 1
    rng = random.Random(20261227)
    for _ in range(20000):
        line = bytes(rng.choice(b"()[]{}ab <>\"\\#\x0b\x0c\x00")
                     for _ in range(rng.randrange(0, 50)))
        check(line)
        n += 1
    cases = {
        b"": b"",
        b"\n": b"true\n",
        b"()\n\n": b"true\ntrue\n",
        b"\n()\n": b"true\ntrue\n",
        b"([{}])()[]\n([)]\n(\n": b"true\nfalse\nfalse\n",
        b'"("\n\\(\n// (\n<(>)\n': b"false\nfalse\nfalse\ntrue\n",
        "(\u2028)\n(\u2029]\n".encode(): b"true\nfalse\n",
        b"\xef\xbb\xbf{}\n(\x00)\n": b"true\ntrue\n",
        b"(" * 10800 + b")" * 10800 + b"\n": b"true\n",
        b"(" * 10800 + b"]" + b")" * 10799 + b"\n": b"false\n",
    }
    for data, want in cases.items():
        assert entry.solve(data) == want, data
    print(f"tests.py: all pass ({n} cross-checked lines, "
          f"{len(cases)} solve cases)")


if __name__ == "__main__":
    main()
