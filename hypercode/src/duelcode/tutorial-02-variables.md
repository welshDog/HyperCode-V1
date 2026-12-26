# Tutorial 02: Variables & Memory 🧠

## 🎯 Learning Objectives

By the end of this tutorial, you will:

- ✅ Understand what variables are in HyperCode
- ✅ Learn how to store and retrieve values
- ✅ Display values with `print`
- ✅ Read a value by its name

---

## 📋 Before You Start

- [ ] Review [Tutorial 01](tutorial-01-hello-world.md).
- [ ] Understand basic HyperCode syntax.
- [ ] Have the HyperCode repository ready.

---

## 🧠 Core Concept

**Variable** = A named storage location for data

In the Python implementation of HyperCode, `var` gives a value a name.
Think of `A` and `B` as labels on two memory cells. You can use those names
again without typing the values.

### 📊 Visual

```ascii
┌─────────────────────────────────────┐
│  Memory cells by name               │
│  ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐      │
│  │ A │ │ B │ │ C │ │ D │ │ E │      │
│  └───┘ └───┘ └───┘ └───┘ └───┘      │
│                                     │
│  Store → Retrieve → Output          │
└─────────────────────────────────────┘
```

---

## Part 1: Store and display two values 💻

Save this example as `variables.hc` in `hypercode/src`. Each statement ends
with `;`. A line starting with `//` is a comment.

```hypercode
// Store a value in cell A
var A = 42;

// Store text in cell B
var B = "Hello";

// Output the values
print(A);
print(B);
```

**What it does:**

- Stores the number 42 in cell A
- Stores "Hello" in cell B
- Displays both values

**Expected program output**

```text
42
Hello
```

### Check the syntax

Open Python in `hypercode/src` and paste this check. It reads the file and
shows the kinds of statements the parser found.

```python
from pathlib import Path
from hypercode.core import Lexer, Parser

source = Path("variables.hc").read_text(encoding="utf-8")
statements = Parser(Lexer(source).tokenize()).parse()
print([type(s).__name__ for s in statements])
```

Look for `['Var', 'Var', 'Print', 'Print']` with no errors above it.
The two declarations come first, then the two print statements.
This check works independently of the [interpreter startup issue](https://github.com/welshDog/HyperCode-V1/issues/35).

---

## Part 2: Try it yourself 🎯

**Exercise:** Create a program that stores a fictional name and age, then displays both.

<details>
<summary>Hint</summary>

Remember to put text values in quotes!

</details>

<details>
<summary>Solution</summary>

```hypercode
// Store the sample details
var name = "Your Name";
var age = 25;

// Display them
print(name);
print(age);
```

</details>

---

## 🎉 Conclusion

- Use `var` and `=` to give a value a name.
- Use `print` to display the value.
- Put quotes around text. Leave numbers unquoted.

**Next:** [Tutorial 03: Math Operations](tutorial-03-math.md)

---

_Ready for more?_ 🚀
