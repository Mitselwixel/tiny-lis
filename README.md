# Tiny LIS — Shortest Python Subsequence

![Python](https://img.shields.io/badge/Python-3-blue)
![Size](https://img.shields.io/badge/main.py-199%20bytes-green)
![make.fun](https://img.shields.io/badge/make.fun-bounty-orange)

Entry for make.fun bounty `u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817`.
Repository: `Mitselwixel/tiny-lis`.

## What it does

Reads the input file under `/input/`, takes every second line starting from the
third line as a space-separated integer sequence, computes the length of the
longest strictly increasing subsequence (LIS) for each sequence using the
patience / bisect method, and appends each length to the corresponding
`.out` file under `/output/`.

## Run instructions

Place the input file in `/input/`, ensure `/output/` exists, then run:

```sh
python3 main.py
```

The result for each sequence is written, one length per line, to the output
file derived from the input filename.

Note: `main.py` is a compact 199-byte implementation with no trailing newline,
written specifically for this bounty entry.
