import pytest

from hypercode.core.lexer import Lexer, TokenType


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ('"Köln"', "Köln"),
        ('"你好，世界"', "你好，世界"),
        ('"café — naïve"', "café — naïve"),
        ('"emoji 🐍"', "emoji 🐍"),
        ('"a\\nKöln"', "a\nKöln"),
        ('"quote: \\" and backslash: \\\\"', 'quote: " and backslash: \\'),
        (r'"\x41\u0042\U00000043"', "ABC"),
    ],
)
def test_string_literals_preserve_unicode_and_decode_escapes(source, expected):
    token = Lexer(source).tokenize()[0]
    assert token.type is TokenType.STRING
    assert token.literal == expected


def test_unicode_survives_parser_input():
    tokens = Lexer('print "Köln";').tokenize()
    assert tokens[1].literal == "Köln"
