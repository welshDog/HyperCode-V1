#!/usr/bin/env python3
"""
HyperCore Interpreter
Run from the repository root with Python 3.10 or later:

    python scripts/HYPERCORE_INTERPRETER.py program.hypercore

The tape starts at zero. Cells wrap modulo 256. A comma reads a character
(EOF stores zero) and a period prints one, without adding a newline.
Use # for comments. Labels, emoji anchors and loop brackets may coexist.
"""

import sys
from dataclasses import dataclass
from typing import Dict, List, Optional
from collections import defaultdict
from difflib import get_close_matches

@dataclass
class Token:
    type: str
    value: str
    line: int
    col: int

class Lexer:
    """Tokenize NeuroCore source into instructions and labels."""

    CORE_INSTRUCTIONS = set('+-<>.,[]')
    EMOJIS = {'🧠', '🎯', '🔄', '📊', '💾', '⚠️'}

    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.line = 1
        self.col = 1
        self.tokens: List[Token] = []

    def error(self, msg: str):
        raise SyntaxError(f"Lexer error at {self.line}:{self.col}: {msg}")

    def peek(self, offset=0) -> Optional[str]:
        """Look ahead at character without consuming."""
        idx = self.pos + offset
        return self.source[idx] if idx < len(self.source) else None

    def consume(self) -> Optional[str]:
        """Consume and return next character."""
        if self.pos >= len(self.source):
            return None
        ch = self.source[self.pos]
        self.pos += 1
        if ch == '\n':
            self.line += 1
            self.col = 1
        else:
            self.col += 1
        return ch

    def skip_whitespace_and_comments(self):
        """Skip whitespace and comment lines."""
        while self.pos < len(self.source):
            ch = self.peek()
            if ch in ' \t\n':
                self.consume()
            elif ch == '#':
                # Skip until end of line
                while self.peek() and self.peek() != '\n':
                    self.consume()
            else:
                break

    def tokenize(self) -> List[Token]:
        """Scan source and produce token list."""
        self.tokens = []

        while self.pos < len(self.source):
            self.skip_whitespace_and_comments()

            if self.pos >= len(self.source):
                break

            start_line, start_col = self.line, self.col
            ch = self.peek()

            # Check for emoji
            if ch in self.EMOJIS:
                emoji = self.consume()
                self.tokens.append(Token('EMOJI', emoji, start_line, start_col))

            elif ch == '[':
                self.consume()
                for prefix, kind in (('flow:', 'LABEL'), ('zero?jump:', 'ZERO_JUMP'), ('jump:', 'JUMP')):
                    if not self.source.startswith(prefix, self.pos):
                        continue
                    for _ in prefix:
                        self.consume()
                    name = self._read_identifier()
                    if not name:
                        self.error(f"Give {prefix} a name, for example [{prefix}start].")
                    if self.peek() != ']':
                        self.error(f"Close the label with ']', for example [{prefix}{name}].")
                    self.consume()
                    self.tokens.append(Token(kind, name, start_line, start_col))
                    break
                else:
                    self.tokens.append(Token('LBRACKET', '[', start_line, start_col))

            elif ch == ']':
                self.consume()
                self.tokens.append(Token('RBRACKET', ']', start_line, start_col))

            elif ch in self.CORE_INSTRUCTIONS:
                self.consume()
                self.tokens.append(Token(ch, ch, start_line, start_col))

            else:
                # Unknown character; skip it (or treat as comment)
                self.consume()

        return self.tokens

    def _read_identifier(self) -> str:
        """Read a letter or underscore followed by letters, digits or underscores."""
        if not self.peek() or not (self.peek().isalpha() or self.peek() == '_'):
            return ''
        ident = ''
        while self.pos < len(self.source):
            ch = self.peek()
            if ch and (ch.isalnum() or ch == '_'):
                ident += self.consume()
            else:
                break
        return ident


class Parser:
    """Parse tokens into an AST."""

    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0

    def peek(self, offset=0) -> Optional[Token]:
        idx = self.pos + offset
        return self.tokens[idx] if idx < len(self.tokens) else None

    def consume(self) -> Optional[Token]:
        tok = self.peek()
        if tok:
            self.pos += 1
        return tok

    def parse(self) -> List:
        """Parse into a flat instruction list."""
        instructions = []
        while self.pos < len(self.tokens):
            tok = self.peek()
            if tok.type == 'EMOJI':
                self.consume()
                instructions.append(('EMOJI', tok.value))
            elif tok.type == 'LABEL':
                self.consume()
                instructions.append(('LABEL', tok.value))
            elif tok.type == 'ZERO_JUMP':
                self.consume()
                instructions.append(('ZERO_JUMP', tok.value))
            elif tok.type == 'JUMP':
                self.consume()
                instructions.append(('JUMP', tok.value))
            elif tok.type in ['+', '-', '<', '>', '.', ',']:
                instr = tok.type
                self.consume()
                instructions.append((instr, None))
            elif tok.type == 'LBRACKET':
                self.consume()
                instructions.append(('[', None))
            elif tok.type == 'RBRACKET':
                self.consume()
                instructions.append((']', None))
            else:
                self.pos += 1
        return instructions


class LabelResolver:
    """Resolve labels to instruction indices."""

    def __init__(self, instructions: List):
        self.instructions = instructions
        self.label_map: Dict[str, int] = {}
        self._resolve()

    def _resolve(self):
        """Two-pass label resolution."""
        # VM.ip counts every parsed instruction, including anchors and labels.
        for index, (kind, name) in enumerate(self.instructions):
            if kind != 'LABEL':
                continue
            if name in self.label_map:
                raise RuntimeError(
                    f"Label '{name}' is defined twice. Rename one [flow:{name}] and its jumps."
                )
            self.label_map[name] = index

        for kind, name in self.instructions:
            if kind in ('ZERO_JUMP', 'JUMP') and name not in self.label_map:
                similar = get_close_matches(name, self.label_map, n=1)
                hint = f"Did you mean '{similar[0]}'?" if similar else f"Add [flow:{name}] at the target."
                raise RuntimeError(f"Cannot find label '{name}'. {hint}")

    def get_target(self, label: str) -> int:
        """Get instruction index for a label."""
        return self.label_map[label]


class VM:
    """Virtual machine: execute NeuroCore bytecode."""

    def __init__(self, instructions: List, label_map: Dict[str, int]):
        self.instructions = instructions
        self.label_map = label_map

        # State
        self.tape: Dict[int, int] = defaultdict(int)  # Sparse array
        self.dp = 0  # Data pointer
        self.ip = 0  # Instruction pointer
        self.running = True

        # Bracket matching cache
        self._bracket_cache: Dict[int, int] = {}
        self._build_bracket_map()

    def _build_bracket_map(self):
        """Pre-compute bracket matching for [ and ]."""
        stack = []
        for index, (kind, _) in enumerate(self.instructions):
            if kind == '[':
                stack.append(index)
            elif kind == ']':
                if not stack:
                    raise RuntimeError(
                        f"Extra ']' at instruction {index + 1}. Add '[' before the loop or remove this ']'."
                    )
                opening = stack.pop()
                self._bracket_cache[opening] = index
                self._bracket_cache[index] = opening
        if stack:
            raise RuntimeError(
                f"Open '[' at instruction {stack[-1] + 1}. Add ']' after the loop body."
            )

    def step(self) -> bool:
        """Execute one instruction. Return True if still running."""
        if not self.running or self.ip >= len(self.instructions):
            self.running = False
            return False

        instr_type, value = self.instructions[self.ip]

        if instr_type == '+':
            self.tape[self.dp] = (self.tape[self.dp] + 1) % 256
        elif instr_type == '-':
            self.tape[self.dp] = (self.tape[self.dp] - 1) % 256
        elif instr_type == '>':
            self.dp += 1
        elif instr_type == '<':
            self.dp -= 1
        elif instr_type == '.':
            print(chr(self.tape[self.dp]), end='', flush=True)
        elif instr_type == ',':
            try:
                ch = sys.stdin.read(1)
                self.tape[self.dp] = ord(ch) if ch else 0
            except EOFError:
                self.tape[self.dp] = 0
        elif instr_type == '[':
            if self.tape[self.dp] == 0:
                # Jump to matching ]
                match_idx = self._bracket_cache[self.ip]
                self.ip = match_idx  # Will increment at end of step
        elif instr_type == ']':
            if self.tape[self.dp] != 0:
                # Jump back to matching [
                match_idx = self._bracket_cache[self.ip]
                self.ip = match_idx  # Will increment at end of step
        elif instr_type == 'JUMP' or (instr_type == 'ZERO_JUMP' and self.tape[self.dp] == 0):
            # The increment below resumes just after the target label.
            self.ip = self.label_map[value]
        elif instr_type in ['EMOJI', 'LABEL']:
            # No-op; don't increment IP separately
            self.ip += 1
            return self.running

        self.ip += 1
        return self.running

    def run(self):
        """Execute until program halts."""
        while self.step():
            pass


def main():
    if len(sys.argv) != 2:
        print("Please give one program file. Try: python scripts/HYPERCORE_INTERPRETER.py hello.hypercore",
              file=sys.stderr)
        return 2

    path = sys.argv[1]
    try:
        with open(path, encoding="utf-8-sig") as source:
            tokens = Lexer(source.read()).tokenize()
        instructions = Parser(tokens).parse()
        resolver = LabelResolver(instructions)
        VM(instructions, resolver.label_map).run()
    except FileNotFoundError:
        print(f"Cannot find '{path}'. Check the filename and the folder you ran the command from.",
              file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print(f"Cannot read '{path}' as UTF-8. Save the program as UTF-8 and try again.", file=sys.stderr)
        return 1
    except (OSError, SyntaxError, RuntimeError) as error:
        print(f"{path}: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
