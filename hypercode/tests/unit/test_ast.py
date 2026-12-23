"""Exercise Node.accept without importing or running the interpreter.

Run from hypercode/ with pytest and pytest-cov installed.
    python -m pytest -o pythonpath=src tests/unit/test_ast.py
Add --cov=hypercode.core.ast --cov-branch to measure dispatch coverage.
"""

from types import SimpleNamespace
from unittest.mock import Mock, sentinel

import pytest

from hypercode.core import Lexer, Parser, ast
from hypercode.core.tokens import Token, TokenType


NAME = Token(TokenType.IDENTIFIER, "x", None, 1, 1)
MINUS = Token(TokenType.MINUS, "-", None, 1, 3)
PAREN = Token(TokenType.LPAREN, "(", None, 1, 2)
RETURN = Token(TokenType.RETURN, "return", None, 1, 1)


@pytest.mark.parametrize(
    "node, handler_name",
    [
        (ast.Literal(0), "visit_Literal"),
        (ast.Variable(NAME), "visit_Variable"),
        (ast.Assign(NAME, ast.Literal(3)), "visit_Assign"),
        (ast.Binary(ast.Variable(NAME), MINUS, ast.Literal(2)), "visit_Binary"),
        (ast.Unary(MINUS, ast.Literal(1)), "visit_Unary"),
        (ast.Grouping(ast.Literal(None)), "visit_Grouping"),
        (ast.Call(ast.Variable(NAME), PAREN, []), "visit_Call"),
        (ast.Get(ast.Variable(NAME), NAME), "visit_Get"),
        (ast.Expression(ast.Literal(0)), "visit_Expression"),
        (ast.Print(ast.Literal("hello")), "visit_Print"),
        (ast.Var(NAME, None), "visit_Var"),
        (ast.Block([]), "visit_Block"),
        (ast.If(ast.Literal(True), ast.Block([]), None), "visit_If"),
        (ast.Fun(NAME, [], []), "visit_Fun"),
        (ast.Return(RETURN, None), "visit_Return"),
        (ast.Intent("explain", []), "visit_Intent"),
        (ast.Program([]), "visit_Program"),
    ],
)
def test_accept_passes_the_original_node_to_its_handler_once(node, handler_name):
    handler = Mock(return_value=sentinel.result)
    visitor = SimpleNamespace(**{handler_name: handler})

    assert node.accept(visitor) is sentinel.result
    handler.assert_called_once_with(node)
    # A copied dataclass compares equal but would break in-place rewrites.
    assert handler.call_args.args[0] is node


def test_missing_handler_names_the_concrete_node_even_with_a_base_handler():
    visitor = SimpleNamespace(visit_Stmt=Mock())
    with pytest.raises(NotImplementedError, match="visit_Print"):
        ast.Print(ast.Literal(0)).accept(visitor)
    visitor.visit_Stmt.assert_not_called()


def test_attribute_error_inside_a_handler_reaches_the_caller():
    error = AttributeError("unknown field")
    visitor = SimpleNamespace(visit_Get=Mock(side_effect=error))
    with pytest.raises(AttributeError) as raised:
        ast.Get(ast.Variable(NAME), NAME).accept(visitor)
    assert raised.value is error


def test_dispatch_uses_the_current_visitor_and_preserves_falsy_results():
    node = ast.Literal(0)
    reader = SimpleNamespace(visit_Literal=lambda expr: expr.value)
    writer = SimpleNamespace(visit_Literal=lambda expr: None)
    assert node.accept(reader) is node.value
    assert node.accept(writer) is None


def test_visitor_can_skip_an_unselected_branch():
    class SelectBranch:
        def visit_If(self, stmt):
            return stmt.then_branch if stmt.condition.accept(self) else stmt.else_branch

        def visit_Literal(self, expr):
            return expr.value

    # There is no visit_Print. The visitor decides which children to visit.
    fallback = ast.Print(ast.Literal("no"))
    branch = ast.If(ast.Literal(False), ast.Print(ast.Literal("yes")), fallback)
    assert branch.accept(SelectBranch()) is fallback


def test_visitor_can_rewrite_a_child_in_place():
    class Double:
        def visit_Literal(self, expr):
            expr.value *= 2

    statement = ast.Print(ast.Literal(5))
    statement.expression.accept(Double())
    assert statement.expression.value == 10


def test_visitor_can_walk_parsed_statements_in_source_order():
    class PrefixPrinter:
        def visit_Expression(self, stmt):
            return stmt.expression.accept(self)

        def visit_Binary(self, expr):
            left = expr.left.accept(self)
            right = expr.right.accept(self)
            return f"({expr.operator.lexeme} {left} {right})"

        def visit_Literal(self, expr):
            return str(expr.value)

    statements = Parser(Lexer("8 - 3 * 2; 7 - 2 - 1;").tokenize()).parse()
    printer = PrefixPrinter()
    assert [stmt.accept(printer) for stmt in statements] == [
        "(- 8 (* 3 2))",
        "(- (- 7 2) 1)",
    ]
