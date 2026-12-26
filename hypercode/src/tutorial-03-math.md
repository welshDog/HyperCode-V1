# Tutorial 03: Math Operations 🔢

## 🎯 Learning Objectives

By the end of this tutorial, you will:

- ✅ Perform basic arithmetic operations
- ✅ Use math operators (+, -, \*, /)
- ✅ Store calculation results
- ✅ Combine math with variables

---

## 📋 Before You Start

- [ ] Review [Tutorial 01](tutorial-01-hello-world.md).
- [ ] Complete Tutorial 02 on variables and memory.
- [ ] Understand basic math concepts.
- [ ] Have the HyperCode repository ready.

Try one example at a time in a scratch file. In the [Tutorial 02](tutorial-02-variables.md)
syntax check, change `variables.hc` to your file name. The check lists statements.
Use the worked results below to check your math.

---

## 🧠 Concept Overview

**Math Operations** = Using operators to calculate values

**Key Points:**

- HyperCode supports +, -, \*, / operators
- Multiplication and division take precedence over addition and subtraction
- Results can be stored in variables

### 📊 Visual Representation

```ascii
┌─────────────────────────────────────────┐
│           Math Operations               │
│                                         │
│  5 + 3  ──►  8                          │
│  10 - 4 ──►  6                          │
│  7 * 2  ──►  14                         │
│  15 / 3 ──►  5.0                        │
│                                         │
│  Calculate → Store → Output             │
└─────────────────────────────────────────┘
```

---

## Part 1: Basic Math 💻

### Step 1: Addition

**Adding numbers is simple with the + operator.**

```hypercode
// Basic addition
var result = 5 + 3;
print(result);
```

**What this does:**

- Calculates 5 + 3
- Stores the result (8) in the variable `result`
- Outputs the value

### Step 2: All Operations

**Try all basic math operations.**

```hypercode
// Addition
var sum = 10 + 5;
print(sum);

// Subtraction
var diff = 20 - 8;
print(diff);

// Multiplication
var prod = 6 * 7;
print(prod);

// Division
var quot = 100 / 4;
print(quot);
```

**Expected output:**

```text
15
12
42
25.0
```

Division returns a floating-point number, so `100 / 4` prints `25.0`.

---

## Part 2: Combining Operations 🚀

### 🔄 Interactive Demo

<details>
<summary>Click to expand the interactive example</summary>

```hypercode
// Store initial values
var x = 10;
var y = 3;

// Multiple operations
var result1 = x + y;
var result2 = x * y;
var result3 = x / y;

// Show all results
print("Results:");
print(result1);
print(result2);
print(result3);
```

**Try it yourself:**

1. Change the values of `x` and `y`. Keep `y` nonzero.
2. Add more operations.
3. Mix operations in one line.

</details>

---

## Part 3: Common Pitfalls & Solutions ⚠️

### ❌ Common Mistake 1

**Problem:** Forgetting the order of operations

Suppose you want to add 2 and 3 first, then multiply the sum by 4.

```hypercode
// This gives an unexpected result if you wanted 20.
var result = 2 + 3 * 4;
print(result);
```

**Why it prints 14**

The program multiplies `3 * 4` first, then adds 2 to 12.

### ✅ Fix 1

Use parentheses to add first.

```hypercode
// The sum is 5, so this prints 20.
var result = (2 + 3) * 4;
print(result);
```

---

## 🎯 Challenges

### Challenge 1: Simple Calculator (Easy ⭐)

**Goal**: Create a program that adds two numbers and outputs the result

**Hint**: Use variables to store the numbers first

<details>
<summary>Solution</summary>

```hypercode
// Store numbers
var num1 = 15;
var num2 = 27;

// Add them
var total = num1 + num2;

// Show result
print("Sum:");
print(total);
```

</details>

### Challenge 2: Average Calculator (Medium ⭐⭐)

**Goal**: Calculate the average of 4 numbers

**Hint**: Sum all numbers, then divide by 4

<details>
<summary>Solution</summary>

```hypercode
// Store numbers
var n1 = 10;
var n2 = 20;
var n3 = 30;
var n4 = 40;

// Calculate average
var sum = n1 + n2 + n3 + n4;
var avg = sum / 4;

// Show result
print("Average:");
print(avg);
```

</details>

### Challenge 3: Temperature Converter (Hard ⭐⭐⭐)

**Goal**: Convert Celsius to Fahrenheit (F = C \* 9/5 + 32)

**Hint**

Add 32 after the division.

<details>
<summary>Solution</summary>

```hypercode
// Store Celsius temperature
var celsius = 25;

// Convert to Fahrenheit
var fahrenheit = (celsius * 9) / 5 + 32;

// Show both
print("Celsius:");
print(celsius);
print("Fahrenheit:");
print(fahrenheit);
```

</details>

---

## 🎉 Conclusion

Congratulations! You've successfully:

- Learned all basic math operations
- Used the order of operations to predict a result
- Created calculator programs
- Combined math with variables

**Key Takeaways:**

- Use +, -, \*, / for math operations
- Parentheses control the order
- Store results in variables
- Math powers up your programs!

---

## 🚀 What's Next?

Change the temperature example to `0` and then `100` degrees Celsius.
Check your answers against `32.0` and `212.0` degrees Fahrenheit.

For a refresher on storing values, revisit [Tutorial 02](tutorial-02-variables.md).

---

## 🎓 Glossary

- **Operator**: A symbol that performs an operation (+, -, \*, /)
- **Operand**: A value that an operator acts on
- **Expression**: A combination of operators and operands
- **Order of Operations**: Rules for which operations happen first
- **Variable**: A named storage location for data

---

## ❓ FAQ

**Why does the temperature converter print `77.0`?**

Multiplying 25 by 9 gives 225. Dividing by 5 gives `45.0`. Adding 32 gives `77.0`.

**What happens if I divide by zero?**

The interpreter reports a division error. Check that the divisor is nonzero.

**How can I display text and numbers together?**

Use separate `print` statements for a label and its value, as in the calculator examples.

---

## 🙏 Acknowledgments

Special thanks to:

- The HyperCode math team for operator implementation
- Tutorial testers who found edge cases
- You, for completing this tutorial!

---

**Ready to continue your journey?** 🚀👊

_Keep calculating!_ 🔢
