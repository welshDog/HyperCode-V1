import pytest

from hypercode.core import Lexer, Parser
from hypercode.core.ast import Print


def parse(source):
    return Parser(Lexer(source).tokenize()).parse()


@pytest.mark.parametrize(
    "source, message, example",
    [
        ("var = 1;", "Expected variable name.", "var score = 1;"),
        ("var n = 1", "Expected ';' after variable declaration.", "var n = 1;"),
        ("print 1", "Expected ';' after value.", "print 1;"),
        ("print ;", "Expected expression.", "print 0;"),
        ("if true) print 1;", "Expected '(' after 'if'.", "if (true) print 1;"),
        ("if (true print 1;", "Expected ')' after if condition.", "if (true) print 1;"),
        ("mix(1, 2;", "Expected ')' after arguments.", "mix(1, 2);"),
        ("box.;", "Expected property name after '.'.", "box.size;"),
        ("1 = 2;", "Invalid assignment target.", "score = 2;"),
    ],
)
def test_diagnostic_offers_a_parseable_example(source, message, example, capsys):
    parse(source)
    output = capsys.readouterr().out
    assert output.startswith("[line 1] Error at ")
    assert message in output
    assert example in output
    assert len(output.splitlines()) == 1
    assert len(parse(example)) == 1
    assert capsys.readouterr().out == ""


@pytest.mark.parametrize("newline", ["\n", "\r\n", "\r"])
def test_location_and_recovery_after_bad_name(newline, capsys):
    program = newline.join(["print 1;", "var = 2;", "print 3;"])
    statements = parse(program)
    assert capsys.readouterr().out.startswith("[line 2] Error at '='")
    assert [s.expression.value for s in statements if isinstance(s, Print)] == [1, 3]


@pytest.mark.parametrize("newline", ["\n", "\r\n", "\r"])
def test_column_after_indented_multiline_comment(newline):
    source = f"print 1;/* a{newline}  b */{newline}   var x = 1;"
    token = next(t for t in Lexer(source).tokenize() if t.lexeme == "var")
    assert (token.line, token.column) == (3, 4)


def test_eof_preserves_the_line_and_suggests_a_terminator(capsys):
    parse("print 1;\nprint 2")
    assert capsys.readouterr().out.startswith("[line 2] Error at end: Expected ';'")
