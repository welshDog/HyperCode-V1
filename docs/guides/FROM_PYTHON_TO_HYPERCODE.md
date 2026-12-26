# From Python to HyperCode: A Beginner's Guide

Welcome to HyperCode! If you're coming from Python, you'll find HyperCode's spatial, flow-based syntax refreshing and intuitive. This guide will help you transition smoothly.

## Key Differences at a Glance

| Python | HyperCode | Notes |
|--------|-----------|-------|
| `x = 5` | `var x = 5` | Explicit variable declaration |
| `def func():` | `func func():` | Function keyword |
| `print(x)` | `print(x)` | Same! |
| `if x > 5:` | `if x > 5 {` | Braces instead of indentation |
| `for i in range(10):` | `for i in 0..10 {` | Range syntax |
| `x + "!"` | `x + "!"` | String concatenation same |

## Variables and Types

**Python:**
```python
name = "Alice"
age = 25
is_student = True
```

**HyperCode:**
```hypercode
var name = "Alice"
var age = 25
var is_student = true
```

**Key change:** Use `var` keyword and lowercase `true`/`false`.

## Functions

**Python:**
```python
def greet(name):
    return f"Hello, {name}!"

result = greet("Alice")
print(result)
```

**HyperCode:**
```hypercode
func greet(name) {
    return "Hello, " + name + "!"
}

var result = greet("Alice")
print(result)
```

**Key changes:**
- `func` instead of `def`
- String concatenation with `+` (no f-strings yet)
- Braces `{}` instead of indentation

## Control Flow

**Python:**
```python
if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")
```

**HyperCode:**
```hypercode
if age >= 18 {
    print("Adult")
} else if age >= 13 {
    print("Teenager")
} else {
    print("Child")
}
```

**Key changes:**
- Braces `{}` for blocks
- `else if` instead of `elif`

## Loops

**Python:**
```python
for i in range(5):
    print(i)

while count > 0:
    count -= 1
```

**HyperCode:**
```hypercode
for i in 0..5 {
    print(i)
}

while count > 0 {
    var count = count - 1
}
```

**Key changes:**
- Range syntax: `0..5` instead of `range(5)`
- No `+=` or `-=` operators (use `var x = x - 1`)

## The Magic of Pipes

HyperCode's superpower is the pipe operator `|`, which lets you chain operations fluently:

```hypercode
// Instead of nested function calls
var result = process(validate(clean(input)))

// Use pipes for clarity
input | clean | validate | process -> result
```

This spatial syntax makes data flow obvious and readable.

## Blocks and Scoping

HyperCode uses `block` for grouping related operations:

```hypercode
block "User Processing" {
    var user_name = "Alice"
    var user_age = 25
    
    user_name | format_name -> formatted
    formatted | print
}
```

## Lists and Arrays

**Python:**
```python
numbers = [1, 2, 3, 4, 5]
total = sum(numbers)
```

**HyperCode:**
```hypercode
var numbers = [1, 2, 3, 4, 5]
var total = numbers | sum
```

## Common Patterns

### Pattern 1: Data Transformation
**Python:**
```python
data = [1, 2, 3, 4, 5]
doubled = [x * 2 for x in data]
```

**HyperCode:**
```hypercode
var data = [1, 2, 3, 4, 5]
var doubled = data | map(x -> x * 2)
```

### Pattern 2: Conditional Assignment
**Python:**
```python
status = "adult" if age >= 18 else "minor"
```

**HyperCode:**
```hypercode
var status = age >= 18 ? "adult" : "minor"
```

## Tips for Python Developers

1. **Embrace the flow**: Think in pipelines, not nested calls
2. **Use spatial grouping**: Related operations belong in blocks
3. **Read left-to-right**: Data flows like reading a sentence
4. **Start simple**: Convert small Python scripts first
5. **Experiment**: HyperCode rewards creative expression

## What's Next?

Check out these examples to see HyperCode in action:
- [Hello World](../../examples/from_python/hello_from_python.hc)
- [Calculator](../../examples/from_python/calculator.hc)
- [List Processing](../../examples/from_python/list_processing.hc)

## Resources

- [HyperCode Language Reference](../reference/LANGUAGE_REFERENCE.md)
- [Design Principles](../reference/DESIGN_PRINCIPLES.md)
- [More Examples](../../examples/README.md)

---

**Remember**: HyperCode is designed for how your brain actually works. If something feels awkward, you're probably still thinking in Python. Give it time—your spatial thinking will thank you!
