# Tiny LIS

[![make.fun bounty](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![entry rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Mitselwixel/tiny-lis/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![entry reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/Mitselwixel/tiny-lis/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

A 199-byte Python solver for the [Tiny LIS](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817) bounty on make.fun: it reads the single input file under `/input/`, computes the length of the longest strictly increasing subsequence for each test case with the patience-sorting / `bisect_left` method, and appends one answer per line to the matching file under `/output/`.

## Run

```bash
python3 main.py
```

The input file holds `T` on the first line, then for each case a line with `N` followed by a line with the sequence. No arguments or dependencies beyond the Python 3 standard library. Each case runs in O(N log N) time and O(N) extra space, and equal values never extend a subsequence, so the result is the strictly increasing length.
