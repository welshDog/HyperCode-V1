"""Check literal values and source spelling separately, including parser handoff."""
import pytest

from hypercode.core.lexer import Lexer, TokenType
from hypercode.core.parser import Parser


@pytest.mark.parametrize(
    "content, expected",
    [
        ("", ""),
        ("Köln", "Köln"),
        ("你好，世界", "你好，世界"),
        ("café — naïve", "café — naïve"),
        ("emoji 🐍", "emoji 🐍"),
        ("e\u0301", "e\u0301"),
        ("مرحبا", "مرحبا"),
        ("नमस्ते", "नमस्ते"),
        ("👩‍💻", "👩‍💻"),
        (r"a\nKöln", "a\nKöln"),
        (r"你\t好\r\n🌙", "你\t好\r\n🌙"),
        (r'quote: \" and backslash: \\', 'quote: " and backslash: \\'),
        (r"\x41\u0042\U00000043", "ABC"),
        (r"雪\x41\u4e2d\U0001f40d", "雪A中🐍"),
        (r"\N{SNOWMAN}雪", "☃雪"),
        (r"\141\142\143", "abc"),
        (r"山\0水", "山\0水"),
        (r"山\0172水", "山\x0f2水"),
        (r"\\n🐍", "\\n🐍"),
        (r"\雪", "\\雪"),
        (r"\\雪", "\\雪"),
        (r"\\\雪", "\\\\雪"),
        (r"\\\\雪", "\\\\雪"),
        (r"山\\\n水", "山\\\n水"),
        (r"山\\u0041水", r"山\u0041水"),
        (r"\\N{SUN}", r"\N{SUN}"),
        (r"\a\b\f\v", "\a\b\f\v"),
        ("# 日本語 // 中文 /* ok */", "# 日本語 // 中文 /* ok */"),
    ],
)
def test_preserve_spelling_and_decode_once(content, expected):
    source = '"' + content + '"'
    token, eof = Lexer(source).tokenize()
    assert token.type is TokenType.STRING
    assert token.lexeme == source
    assert token.literal == expected
    assert eof.type is TokenType.EOF
    assert eof.column == len(source) + 1


@pytest.mark.parametrize("body", [r"\x0", r"\u1", r"\U00110000", r"\N{NO SUCH NAME}"])
def test_invalid_escape_preserves_entire_body(body):
    raw = r"a\t山" + body
    assert Lexer('"' + raw + '"').tokenize()[0].literal == raw


@pytest.mark.filterwarnings("ignore:invalid escape sequence")
def test_unknown_escape_preserves_backslash():
    assert Lexer(r'"A\qB"').tokenize()[0].literal == r"A\qB"


@pytest.mark.parametrize("quote", ["'", '"'])
def test_parser_receives_decoded_literal(quote):
    source = "print " + quote + r"Köln\n上海" + quote + ";"
    tokens = Lexer(source).tokenize()
    statement, = Parser(tokens).parse()
    assert statement.expression.value == "Köln\n上海"


def test_reuse_does_not_carry_previous_literal():
    lexer = Lexer()
    assert lexer.tokenize('"東京"')[0].literal == "東京"
    assert lexer.tokenize(r"'l\'été'")[0].literal == "l'été"


def test_literals_next_to_comments_and_numbers():
    tokens = Lexer(r'let x = 0x10 + 0b11 + 0o12 + .25 + 1e3 /* λ */ "α" true false null').tokenize()
    assert [t.literal for t in tokens if t.type is TokenType.NUMBER] == [16, 3, 10, 0.25, 1000]
    assert [(t.type, t.literal) for t in tokens[-5:]] == [
        (TokenType.STRING, "α"),
        (TokenType.TRUE, True),
        (TokenType.FALSE, False),
        (TokenType.NIL, None),
        (TokenType.EOF, None),
    ]


def test_error_column_counts_source_characters():
    with pytest.raises(SyntaxError, match="line 1, column 6"):
        Lexer('"你好" @').tokenize()


def test_empty_input_is_distinct_from_an_empty_string_literal():
    with pytest.raises(ValueError, match="No source code"):
        Lexer().tokenize()
