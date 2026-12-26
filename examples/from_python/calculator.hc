// Calculator Example - Python to HyperCode
// Demonstrates functions, conditionals, and user interaction

// Python version would use:
// def add(a, b): return a + b
// def subtract(a, b): return a - b
// etc.

// HyperCode version with spatial flow:
func add(a, b) {
    return a + b
}

func subtract(a, b) {
    return a - b
}

func multiply(a, b) {
    return a * b
}

func divide(a, b) {
    if b == 0 {
        return "Error: Division by zero"
    }
    return a / b
}

// Example usage
var x = 10
var y = 5

// Traditional function calls
var sum = add(x, y)
print("Sum: " + sum)

// Using pipes for cleaner flow
var diff = subtract(x, y)
print("Difference: " + diff)

var product = multiply(x, y)
print("Product: " + product)

var quotient = divide(x, y)
print("Quotient: " + quotient)

// Complex calculation with pipes
var result = x | add(y) | multiply(2) -> final
print("Final result: " + final)
