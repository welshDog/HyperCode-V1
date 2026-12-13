"""Measure tokenization and tokenization plus parsing on the same inputs."""

import hashlib
import statistics
import timeit

from hypercode.core.lexer import Lexer
from hypercode.core.parser import Parser


def benchmark_lexer(source: str, iterations: int = 1000, *, parse=False) -> dict:
    """Return a warm batch average. Propagate lexer errors to the caller."""
    if iterations < 1:
        raise ValueError("iterations must be positive")

    def run():
        tokens = Lexer(source).tokenize()
        if parse:
            Parser(tokens).parse()
        return tokens

    tokens = run()
    elapsed = timeit.timeit(run, number=iterations)
    return {
        "avg_time_ms": elapsed * 1000 / iterations,
        "tokens_count": len(tokens),
        "errors": [],
        "iterations": iterations,
    }


def print_benchmark_results(results: dict):
    print(f"Average time per lex: {results['avg_time_ms']:.4f} ms")
    print(f"Total tokens: {results['tokens_count']}")
    print(f"Iterations: {results['iterations']}")


def workloads():
    yield "short", "var count = 5;\nprint(count);", 2
    yield (
        "arithmetic",
        (
            "var subtotal = 0;\n"
            + "subtotal = subtotal + 4 * 17;\n" * 140
            + "print(subtotal);"
        ),
        142,
    )
    yield "dates", "var date = 20261214;\n" * 150, 150
    yield "mixed", ('var ready = true;\nif (ready) print("board"); // next\n' * 64), 128
    yield "comments", "// start\n/* one\n two */\n" * 60 + 'print("done");', 1


if __name__ == "__main__":
    print("Median ms per call, seven batches of 20, including lexer construction")
    print("case           tokens    lex ms   lex+parse ms   token/AST digest")
    for name, source, expected in workloads():
        tokens = Lexer(source).tokenize()
        program = Parser(tokens).parse()
        if len(program) != expected:
            raise RuntimeError(f"{name} expected {expected} statements")
        # Compare the same Python version across revisions. Keep hashing and
        # structural checks outside the timed section.
        digest = hashlib.sha256(repr((tokens, program)).encode()).hexdigest()
        times = []
        for parse in (False, True):
            times.append(
                statistics.median(
                    benchmark_lexer(source, 20, parse=parse)["avg_time_ms"]
                    for _ in range(7)
                )
            )
        print(
            f"{name:<13} {len(tokens):>7} {times[0]:>9.4f} {times[1]:>14.4f}   {digest}"
        )
