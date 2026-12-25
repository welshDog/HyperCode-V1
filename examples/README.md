# HyperCode Examples

This directory contains three progressive examples that demonstrate HyperCode's syntax and features.

## 📚 Examples Overview

### 1. **01_hello_world.hc** - Introduction
The simplest possible HyperCode program. Demonstrates the `THINK` command for outputting text.

**What you'll learn:**
- Basic output with `THINK`
- HyperCode's minimal, clean syntax

**How to run:**
```bash
node examples/01_hello_world.hc
```

---

### 2. **02_variables_and_loops.hc** - Intermediate
Shows how to work with variables, loops, and flow blocks.

**What you'll learn:**
- Setting variables with `SET ... TO ...`
- Using loops with `LOOP ... => ...`
- Chaining commands in `FLOW` blocks
- The `ECHO` command for repeated output

**How to run:**
```bash
node examples/02_variables_and_loops.hc
```

---

### 3. **03_fizzbuzz.hc** - Practical Application
A practical example demonstrating the classic FizzBuzz problem in HyperCode's spatial logic style.

**What you'll learn:**
- How HyperCode expresses common programming patterns
- Spatial logic over sequential thinking
- Real-world problem solving with HyperCode

**How to run:**
```bash
node examples/03_fizzbuzz.hc
```

---

## 🚀 Getting Started

If you haven't installed HyperCode yet:

```bash
# Clone the repository
git clone https://github.com/welshDog/HyperCode-V1.git
cd HyperCode-V1

# Install dependencies
npm install

# Run an example
node examples/01_hello_world.hc
```

## 📖 Syntax Reference

### Basic Commands

- **THINK "message"** - Output a message to the console
- **ECHO "message"** - Output a message (used in loops)
- **SET variable TO value** - Assign a value to a variable
- **LOOP count => command** - Repeat a command multiple times
- **FLOW [ commands ]** - Chain multiple commands together

### Example Syntax

```hypercode
# Output
THINK "Hello, World!"

# Variables
SET count TO 5

# Loops
LOOP 3 => ECHO "Repeated message"

# Flow blocks
FLOW [
  THINK "Step 1",
  ECHO "Step 2",
  THINK "Step 3"
]
```

## 🎯 Design Philosophy

These examples demonstrate HyperCode's core principles:

- **Spatial Logic**: Think in connections, not step-by-step procedures
- **Minimal Noise**: No syntax clutter, just clear intent
- **Neurodivergent-First**: Designed for how brains actually work
- **AI-Native**: Built to work seamlessly with AI models

## 📝 Notes

- These examples use the TypeScript-based HyperCode interpreter
- The syntax is designed to be intuitive and accessible
- Each example builds on concepts from the previous one
- Comments start with `#` and explain what each section does

## 🔗 Learn More

- [Main README](../README.md) - Full HyperCode documentation
- [HyperCode Showcase](../HyperCode%20showcase/README.md) - Additional resources
- [Contributing Guide](../CONTRIBUTING.md) - How to contribute examples

---

**Happy coding! 🧠⚡**
