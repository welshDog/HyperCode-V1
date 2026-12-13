"""Parser behavior from source text through AST construction.

From hypercode/ with src on PYTHONPATH and pytest and coverage installed:
    python -m coverage run --branch --source=src/hypercode/core -m pytest -q tests/test_parser_behavior.py
    python -m coverage report -m --fail-under=80 src/hypercode/core/parser.py
"""

import pytest

from hypercode.core import Lexer, Parser, ast


def parse(source):
    return Parser(Lexer(source).tokenize()).parse()


def expression(source):
    (statement,) = parse(f"{source};")
    assert isinstance(statement, ast.Expression)
    return statement.expression


def test_whitespace_yields_no_statements():
    assert parse(" \n\t") == []


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("3.25", 3.25),
        (".5", 0.5),
        ("1e-3", 0.001),
        ("2.0", 2.0),
        ("0xFF", 255),
        ("1_500", 1500),
        ('"12"', "12"),
        ("true", True),
        ("false", False),
        ("null", None),
    ],
)
def test_literal_preserves_value_and_type(source, expected):
    literal = expression(source)
    assert isinstance(literal, ast.Literal)
    assert literal.value == expected
    assert type(literal.value) is type(expected)


def test_arithmetic_binds_before_comparison_and_equality():
    equality = expression("1 + 2 * 3 <= 7 == true")
    assert isinstance(equality, ast.Binary)
    assert equality.operator.lexeme == "=="
    assert equality.right == ast.Literal(True)
    comparison = equality.left
    assert comparison.operator.lexeme == "<="
    assert comparison.right == ast.Literal(7)
    addition = comparison.left
    assert addition.operator.lexeme == "+"
    assert addition.left == ast.Literal(1)
    assert addition.right.operator.lexeme == "*"
    assert addition.right.left == ast.Literal(2)
    assert addition.right.right == ast.Literal(3)


def test_grouping_overrides_precedence():
    product = expression("(1 + 2) * 3")
    assert product.operator.lexeme == "*"
    assert isinstance(product.left, ast.Grouping)
    assert product.left.expression.operator.lexeme == "+"


def test_subtraction_is_left_associative():
    result = expression("8 - 3 - 2")
    assert result.operator.lexeme == "-"
    assert result.right == ast.Literal(2)
    assert result.left.operator.lexeme == "-"
    assert result.left.left == ast.Literal(8)
    assert result.left.right == ast.Literal(3)


def test_unary_operations_nest_before_division():
    division = expression("!-x / 2")
    assert division.operator.lexeme == "/"
    assert isinstance(division.left, ast.Unary)
    assert division.left.operator.lexeme == "!"
    assert division.left.right.operator.lexeme == "-"
    assert division.left.right.right.name.lexeme == "x"


def test_assignment_is_right_associative():
    assignment = expression("a = b = 42")
    assert isinstance(assignment, ast.Assign)
    assert assignment.name.lexeme == "a"
    assert isinstance(assignment.value, ast.Assign)
    assert assignment.value.name.lexeme == "b"
    assert assignment.value.value == ast.Literal(42)


def test_calls_and_properties_chain_in_source_order():
    prop = expression("factory().build(2, x).value")
    assert isinstance(prop, ast.Get)
    assert prop.name.lexeme == "value"
    call = prop.object
    assert isinstance(call, ast.Call)
    first, second = call.arguments
    assert first == ast.Literal(2)
    assert isinstance(second, ast.Variable)
    assert second.name.lexeme == "x"
    assert call.callee.name.lexeme == "build"
    factory = call.callee.object
    assert isinstance(factory, ast.Call)
    assert factory.callee.name.lexeme == "factory"
    assert factory.arguments == []


def test_variable_declarations_with_and_without_initializer():
    first, second = parse("var a; var b = a;")
    assert isinstance(first, ast.Var)
    assert first.name.lexeme == "a"
    assert first.initializer is None
    assert second.name.lexeme == "b"
    assert second.initializer.name.lexeme == "a"


def test_nested_blocks_end_at_the_matching_brace():
    inner = ast.Block([ast.Print(ast.Literal(1))])
    assert parse("{ {} { print 1; } } print 2;") == [
        ast.Block([ast.Block([]), inner]),
        ast.Print(ast.Literal(2)),
    ]


def test_else_binds_to_the_nearest_if():
    (outer,) = parse("if (true) if (false) print 1; else print 2;")
    assert isinstance(outer, ast.If)
    assert outer.condition == ast.Literal(True)
    assert outer.else_branch is None
    inner = outer.then_branch
    assert isinstance(inner, ast.If)
    assert inner.condition == ast.Literal(False)
    assert inner.then_branch == ast.Print(ast.Literal(1))
    assert inner.else_branch == ast.Print(ast.Literal(2))


def test_function_parameters_and_return_value():
    (function,) = parse("function ratio(x, y) { return x / y; }")
    assert isinstance(function, ast.Fun)
    assert function.name.lexeme == "ratio"
    assert [param.lexeme for param in function.params] == ["x", "y"]
    (statement,) = function.body
    assert isinstance(statement, ast.Return)
    assert statement.value.operator.lexeme == "/"
    assert statement.value.left.name.lexeme == "x"
    assert statement.value.right.name.lexeme == "y"


def test_parameterless_function_can_return_without_a_value():
    (function,) = parse("function stop() { return; }")
    assert function.params == []
    (statement,) = function.body
    assert isinstance(statement, ast.Return)
    assert statement.value is None


def test_function_accepts_255_parameters(capsys):
    names = [f"arg{i}" for i in range(255)]
    (function,) = parse(f"function f({', '.join(names)}) {{}}")
    assert [param.lexeme for param in function.params] == names
    assert capsys.readouterr().out == ""


def test_function_reports_the_first_excess_parameter(capsys):
    params = ", ".join(f"arg{i}" for i in range(256))
    parse(f"function f({params}) {{}}")
    assert (
        "Error at 'arg255': Can't have more than 255 parameters."
        in capsys.readouterr().out
    )


def test_intent_keeps_description_and_body():
    assert parse('intent "count" { print 1; print 2; }') == [
        ast.Intent("count", [ast.Print(ast.Literal(1)), ast.Print(ast.Literal(2))])
    ]


@pytest.mark.parametrize(
    ("source", "message"),
    [
        ("var x = ;", "Expected expression."),
        ("var 123;", "Expected variable name."),
        ("var 123", "Expected variable name."),
        ("user.;", "Expected property name"),
        ("fn(1, 2;", "Expected ')' after arguments."),
        ("if true) 1;", "Expected '(' after 'if'."),
    ],
)
def test_recovers_at_next_statement(source, message, capsys):
    assert parse(f"{source} print 7;") == [ast.Print(ast.Literal(7))]
    assert message in capsys.readouterr().out


@pytest.mark.parametrize(
    ("source", "message"),
    [
        ("print 1", "Expected ';' after value."),
        ("(1 + 2", "Expected ')' after expression."),
        ("{ print 1;", "Expected '}' after block."),
    ],
)
def test_incomplete_input_reports_end_of_file(source, message, capsys):
    assert parse(source) == []
    assert f"Error at end: {message}" in capsys.readouterr().out


def test_invalid_assignment_identifies_the_equals_sign(capsys):
    parse("a + b = 1;")
    assert "Error at '=': Invalid assignment target." in capsys.readouterr().out
