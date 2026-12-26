# Checking string literals

Run these commands from the inner `hypercode/` directory using a Python environment with pytest and coverage installed.

```sh
export PYTHONPATH=src
python -m coverage run --rcfile=/dev/null --source=src/hypercode/core -m pytest -q tests/test_unicode_lexer_regression.py
python -m coverage report --rcfile=/dev/null -m src/hypercode/core/lexer.py
python -m pytest -q tests/test_lexer.py tests/test_lexer_extended.py tests/test_parser.py tests/test_unicode_lexer_regression.py
```

The regression suite checks source spelling, the decoded token, and the value handed to the parser. A learner typing `print "Köln\n上海";` should see both names preserved in the syntax tree with one newline between them. The lexeme should still contain the two characters `\n`.

The decoder preserves the existing Python escape vocabulary, including octal and named characters. Unknown escapes keep their backslash. When a recognized escape is malformed the whole unquoted body is kept verbatim. Escaped backslash pairs immediately before a non-ASCII character each contribute one literal backslash. An unpaired one also stays literal.

These tests stop at the parser. They do not require the interpreter or any external services.
