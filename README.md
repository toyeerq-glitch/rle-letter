[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/toyeerq-glitch/rle-letter/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/toyeerq-glitch/rle-letter/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

# rle-letter

An offline run-length decoder for Python 3.13. Each lowercase ASCII letter
is followed by a positive decimal count. For example, `a3b2c1` expands to
`aaabbc`. Adjacent runs may use the same letter.

## Run it

```sh
python3 -P -s main.py
```

Place a single file named `<id>.in` in `/input`. The program writes
`/output/<id>.out` with exactly one trailing LF, including on Windows.
Set `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` to override either directory.
The output directory is created if needed. No packages are required.

## Decoding

One byte translation extracts the letters. A second replaces letters with
spaces so that splitting yields the decimal counts in the same order.
For fewer than 1,024 pairs, the decoder converts each count directly.
For larger inputs, it builds one dictionary per letter with expansions
for counts 1 through 31. Two nested calls to `map` select each letter's
dictionary and look up the original count bytes. Larger counts are expanded
on demand. A single join assembles the result.

The decoder assumes valid input with at most 100,000 pairs and 1,000,000
decoded letters. Time and space are linear in the combined input and output
size.

## Local measurements

Mean CPU milliseconds per call to `decode` on Windows with CPython 3.14.4,
measured with `time.process_time_ns()`. Each version ran six batches of
12 calls per input, alternating which version ran first. The baseline
converted every count with `int` and joined a generator of repeated letters.

| Input | Baseline (ms) | Final (ms) |
| --- | ---: | ---: |
| p1-practice | 9.33 | 4.99 |
| p2-large | 17.14 | 8.90 |
| 100,000 runs of length 10 | 21.70 | 11.72 |
| 99,999 singletons followed by a run of 900,001 | 13.89 | 7.16 |

These measurements include table construction and ASCII encoding. They
exclude interpreter startup and file I/O. The official grader times the
whole process on Python 3.13.
