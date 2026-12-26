// Hello World - Python to HyperCode Translation
// This example shows the simplest possible program

// Python version:
// print("Hello, World!")
// name = "Alice"
// print(f"Hello, {name}!")

// HyperCode version:
var message = "Hello, World!"
print(message)

var name = "Alice"
var greeting = "Hello, " + name + "!"
print(greeting)

// Using pipes for cleaner flow
var name2 = "Bob"
name2 | format_greeting -> greeting2
print(greeting2)

func format_greeting(n) {
    return "Hello, " + n + "!"
}
