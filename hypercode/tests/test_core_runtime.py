"""Regression tests for the tree-walking interpreter.

From hypercode/ with pytest and pytest-cov installed, run
PYTHONPATH=src python -m pytest tests/test_core_runtime.py --cov=hypercode.core.interpreter --cov-report=term-missing

Construct AST nodes directly to isolate runtime semantics from parser changes.
"""
import unittest
from contextlib import redirect_stdout
from io import StringIO

import pytest

from hypercode.core import ast as nodes
from hypercode.core.interpreter import Environment, HyperCodeFunction, Interpreter
from hypercode.core.tokens import Token, TokenType


def token(name, text=""):
    return Token(TokenType[name], text or name, None, 1, 1)


class RuntimeTests(unittest.TestCase):
    def setUp(self):
        self.vm = Interpreter()

    def test_scope_restored_after_error(self):
        name = token("IDENTIFIER", "x")
        with self.assertRaises(RuntimeError):
            self.vm.execute(nodes.Block([nodes.Print(nodes.Variable(name))]))
        self.assertIs(self.vm.environment, self.vm.globals)

    def test_nested_scope_assignment(self):
        name = token("IDENTIFIER", "x")
        self.vm.execute(nodes.Var(name, nodes.Literal(2)))
        self.vm.execute(nodes.Block([nodes.Expression(nodes.Assign(name, nodes.Literal(4)))]))
        self.assertEqual(self.vm.evaluate(nodes.Variable(name)), 4)

    def test_missing_assignment(self):
        with self.assertRaises(RuntimeError):
            Environment().assign(token("IDENTIFIER", "missing"), 1)

    def test_call_and_return(self):
        name = token("IDENTIFIER", "identity")
        arg = token("IDENTIFIER", "value")
        fn = nodes.Fun(name, [arg], [nodes.Return(token("RETURN"), nodes.Variable(arg))])
        self.vm.execute(fn)
        self.assertIsInstance(self.vm.globals.get(name), HyperCodeFunction)
        call = nodes.Call(nodes.Variable(name), token("RPAREN"), [nodes.Literal(42)])
        self.assertEqual(self.vm.evaluate(call), 42)
        call.arguments = []
        with self.assertRaises(RuntimeError):
            self.vm.evaluate(call)

    def test_bad_call(self):
        with self.assertRaises(RuntimeError):
            self.vm.evaluate(nodes.Call(nodes.Literal(3), token("RPAREN"), []))

    def test_branch_and_print(self):
        stream = StringIO()
        with redirect_stdout(stream):
            for value in (None, True, "text"):
                self.vm.interpret([nodes.If(nodes.Literal(value), nodes.Print(nodes.Literal(1)),
                                            nodes.Print(nodes.Literal(0)))])
        self.assertEqual(stream.getvalue(), "0\n1\n1\n")

    def test_unary(self):
        self.assertEqual(self.vm.evaluate(nodes.Unary(token("MINUS"), nodes.Literal(2))), -2)
        self.assertTrue(self.vm.evaluate(nodes.Unary(token("BANG"), nodes.Literal(None))))
        with self.assertRaises(RuntimeError):
            self.vm.evaluate(nodes.Unary(token("MINUS"), nodes.Literal("x")))

    def test_interpret_reports_undefined_variable(self):
        stream = StringIO()
        with redirect_stdout(stream):
            self.vm.interpret([nodes.Print(nodes.Variable(token("IDENTIFIER", "missing")))])
        self.assertIn("Undefined variable 'missing'", stream.getvalue())

    def test_uninitialized_variable_is_none(self):
        name = token("IDENTIFIER", "x")
        self.vm.execute(nodes.Var(name, None))
        self.assertIsNone(self.vm.evaluate(nodes.Variable(name)))


@pytest.mark.parametrize(
    "op, left, right, expected",
    [
        ("PLUS", 2, 3, 5),
        ("PLUS", "a", "b", "ab"),
        ("PLUS", 1, "a", RuntimeError),
        ("MINUS", 5, 2, 3),
        ("MINUS", 1, "a", RuntimeError),
        ("STAR", 2, 4, 8),
        ("STAR", "a", 2, RuntimeError),
        ("SLASH", 5, 2, 2.5),
        ("SLASH", 1, 0, RuntimeError),
        ("SLASH", 1, "a", RuntimeError),
        ("LESS", 1, 1, False),
        ("LESS_EQUAL", 1, 1, True),
        ("GREATER", 2, 2, False),
        ("GREATER_EQUAL", 2, 2, True),
        ("EQUAL_EQUAL", 2, 2, True),
        ("BANG_EQUAL", 2, 3, True),
    ],
)
def test_binary_expression(op, left, right, expected):
    vm = Interpreter()
    expr = nodes.Binary(nodes.Grouping(nodes.Literal(left)), token(op), nodes.Literal(right))
    if expected is RuntimeError:
        with pytest.raises(RuntimeError):
            vm.evaluate(expr)
    else:
        assert vm.evaluate(expr) == expected
