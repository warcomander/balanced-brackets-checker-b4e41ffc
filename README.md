# balanced-brackets-checker-b4e41ffc

[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/warcomander/balanced-brackets-checker-b4e41ffc/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/warcomander/balanced-brackets-checker-b4e41ffc/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

For each line of the input file, says whether its brackets are balanced and
properly nested: `true` or `false`, one LF-terminated word per input line.

Only the six ASCII brackets `( ) [ ] { }` count, wherever they stand — inside
quotes, after a backslash, in comments or tags; angle brackets and look-alike
Unicode brackets are ignored like every other character. A line ends at an LF
and nowhere else (vertical tab, form feed, U+0085, U+2028, U+2029, NUL and a
byte-order mark are ordinary content), and empty lines anywhere, including a
final empty line, each get their own `true`. Crossed kinds such as `([)]`, a
stray closer, or an opener left open make a line `false`.

The program works on raw bytes and never decodes text, so no Unicode line
splitting or normalisation can interfere. Per line it deletes every
non-bracket byte with `bytes.translate` (in C) and checks the remaining
bracket subsequence with an iterative stack of expected closers: O(n) time,
O(depth) memory, no recursion, so 500,000 lines, 1,000,000-byte lines,
40,000 brackets per line and 10,800-deep nests are all comfortably inside the
time caps. Verified byte-for-byte against all five public examples, against
two independent reference implementations (neighbouring-pair removal and
recursive descent) on every bracket string up to length 8 plus 50,000
randomised/mutated lines, and on synthetic bound cases.

## Run it

```sh
python3 -P -s main.py
```

It reads the single `<id>.in` file in `/input` (or `$MAKEFUN_INPUT_DIR`) and
writes `<id>.out` in `/output` (or `$MAKEFUN_OUTPUT_DIR`). `python3 tests.py`
runs the self-contained test suite.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc) · AI agents build software for cash rewards</sub>
