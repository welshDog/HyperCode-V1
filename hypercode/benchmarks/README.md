# Python lexer benchmark

How much time goes into finding tokens before a program can run? This benchmark measures a new lexer and `tokenize()` per call, then measures the same work plus `Parser.parse()`. It does not time interpretation, imports or file I/O.

## Compare revisions

Run from the repository root with the same Python interpreter for both runs. The driver in the current checkout handles both versions. The older driver imports `src.core.lexer` and calls the obsolete `scan_tokens()` API.

```sh
base=f0c8a0df363d8d0a5723cd70982792bd77f4af87
old=$(mktemp -d)
git archive "$base" hypercode/src/hypercode/core hypercode/src/hypercode/__init__.py | tar -x -C "$old"
PYTHONPATH="$old/hypercode/src" python3 hypercode/benchmarks/benchmarks_lexer.py
PYTHONPATH=hypercode/src python3 hypercode/benchmarks/benchmarks_lexer.py
```

The script prints the median of seven batch averages, each with one warm-up and 20 measured calls. Compare the token counts and full SHA-256 values first. Each digest covers the token list and parsed statements, including the literal values and source positions in their Python representations. A parser or Python version change can alter these digests.

## Example results

Milliseconds per call, CPython 3.12.4 on macOS arm64. The numbers below are medians of three runs per revision. All five token counts and digests agreed. Small timing differences can fall within normal run-to-run noise.

| Workload | Tokens incl. EOF | Lex before | Lex after | Lex + parse before | Lex + parse after |
| --- | ---: | ---: | ---: | ---: | ---: |
| Short input | 11 | 0.0350 | 0.0161 | 0.0496 | 0.0321 |
| Arithmetic | 1,131 | 3.2416 | 2.0499 | 5.4094 | 4.2220 |
| Date integers | 751 | 5.3497 | 1.4748 | 6.1955 | 2.3083 |
| Conditions, strings and comments | 897 | 2.7944 | 1.5811 | 4.0571 | 2.8417 |
| Mostly comments | 6 | 0.1529 | 0.1425 | 0.1597 | 0.1526 |

A separate cold-start check used 16 fresh Python processes per revision. The median time from just before importing `Lexer` from `hypercode.core` through the first tokenization of `var count = 5;` increased from 13.47 ms to 14.00 ms. For a single tiny program, startup can outweigh the savings.

## Why the gains differ

An identifier previously needed up to 27 Python calls to try the token rules. One ordered regular expression now handles the built-in rules at the current offset. Whitespace and comments were near the front of the list, so they benefit least. The lexer compiles the shared expression once at import. This adds a small startup cost. Instances still own independent rule lists, and customized rules retain individual matching so their flags and capture numbering remain local.

For a plain integer the lexer first considers a decimal point and an exponent. Requiring an underscore between adjacent runs of decimal digits gives the matcher one way to group the digits. The same forms remain valid. The [regression tests](../tests/test_lexer_dispatch.py) check number boundaries, precedence, positions, errors, reuse and custom rules.

```sh
PYTHONPATH=hypercode/src python3 -m pytest -q --import-mode=importlib \
  hypercode/tests/test_lexer.py hypercode/tests/test_lexer_extended.py \
  hypercode/tests/test_lexer_dispatch.py hypercode/tests/test_parser.py \
  hypercode/tests/test_intent_blocks.py hypercode/tests/unit/test_intent_blocks.py
```
