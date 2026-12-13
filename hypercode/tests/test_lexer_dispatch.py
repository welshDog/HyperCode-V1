"""Public lexer behaviour across overlapping token rules."""

import re
from itertools import chain

import pytest

from hypercode.core.lexer import Lexer
from hypercode.core.tokens import Token, TokenType as T


@pytest.mark.parametrize(
    ("text", "value"),
    [
        ("20261214", 20261214),
        ("2026_12_14", 20261214),
        ("1_024.75", 1024.75),
        ("1_2.5e+2", 1250.0),
        ("9E-2", 0.09),
        ("7_2E3", 72000.0),
        (".5e+2", 50.0),
        ("0x2f", 47),
        ("0B10", 2),
        ("0o737", 479),
    ],
)
def test_numeric_rule_preserves_text_value_and_position(text, value):
    number, end = Lexer("  " + text).tokenize()
    assert number == Token(T.NUMBER, text, value, 1, 3)
    assert type(number.literal) is type(value)
    assert end == Token(T.EOF, "", None, 1, 3 + len(text))


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("if iffy", [(T.IF, "if"), (T.IDENTIFIER, "iffy")]),
        ("5. .4", [(T.NUMBER, "5"), (T.DOT, "."), (T.NUMBER, ".4")]),
        ("3e+", [(T.NUMBER, "3"), (T.IDENTIFIER, "e"), (T.PLUS, "+")]),
        ("6__0", [(T.NUMBER, "6"), (T.IDENTIFIER, "__0")]),
        ("!=! ==", [(T.BANG_EQUAL, "!="), (T.BANG, "!"), (T.EQUAL_EQUAL, "==")]),
        ("/* / */ / // note", [(T.SLASH, "/")]),
        ("# first\r\nvar /*hidden*/ v", [(T.VAR, "var"), (T.IDENTIFIER, "v")]),
    ],
)
def test_first_matching_rule_wins(text, expected):
    assert [(t.type, t.lexeme) for t in Lexer(text).tokenize()] == [
        *expected,
        (T.EOF, ""),
    ]


def test_comment_delimiters_inside_a_string_and_offsets_after_skips():
    assert Lexer('/* k */return "a//b#";').tokenize() == [
        Token(T.RETURN, "return", None, 1, 8),
        Token(T.STRING, '"a//b#"', "a//b#", 1, 15),
        Token(T.SEMICOLON, ";", None, 1, 22),
        Token(T.EOF, "", None, 1, 23),
    ]


def test_source_cursor_points_to_first_character_during_token_emission():
    offsets = []

    class TrackingLexer(Lexer):
        def _add_token(self, token_type, lexeme):
            offsets.append((self.pos, lexeme))
            super()._add_token(token_type, lexeme)

    TrackingLexer("  if value;").tokenize()
    assert offsets == [(2, "if"), (5, "value"), (10, ";"), (11, "")]


def test_invalid_input_stops_at_the_gap_and_lexer_can_be_reused():
    lexer = Lexer("a=3; @ print(true);")
    with pytest.raises(SyntaxError, match="Invalid character '@' at line 1, column 6"):
        lexer.tokenize()
    assert lexer.tokenize("true") == [
        Token(T.TRUE, "true", True, 1, 1),
        Token(T.EOF, "", None, 1, 5),
    ]
    with pytest.raises(ValueError):
        lexer.tokenize("")


def test_custom_rule_precedence_is_local_to_the_instance():
    custom = Lexer("stop")
    custom.token_patterns.insert(0, (T.RETURN, re.compile("stop")))
    assert custom.tokenize()[0].type == T.RETURN
    assert Lexer("stop").tokenize()[0].type == T.IDENTIFIER
    custom.token_patterns.reverse()
    assert custom.tokenize()[0].type == T.IDENTIFIER


def test_custom_rules_can_be_supplied_as_a_single_pass_iterable():
    class Shortcuts(Lexer):
        TOKENS = chain([(T.RETURN, "stop")], Lexer.TOKENS)

    assert [t.type for t in Shortcuts("stop value").tokenize()] == [
        T.RETURN,
        T.IDENTIFIER,
        T.EOF,
    ]
    lexer = Lexer("stop")
    lexer.token_patterns = iter([(T.RETURN, re.compile("stop"))])
    assert lexer.tokenize()[0].type == T.RETURN


def test_custom_flags_and_captures_stay_local_to_the_pattern():
    class Shortcuts(Lexer):
        TOKENS = [(T.RETURN, re.compile(r"(go)\1", re.IGNORECASE))] + Lexer.TOKENS

    assert Shortcuts("GOgo end").tokenize() == [
        Token(T.RETURN, "GOgo", None, 1, 1),
        Token(T.IDENTIFIER, "end", None, 1, 6),
        Token(T.EOF, "", None, 1, 9),
    ]
    with pytest.raises(SyntaxError):
        Shortcuts("?").tokenize()
