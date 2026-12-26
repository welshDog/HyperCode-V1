// List Processing - Python to HyperCode
// Shows how to work with lists and arrays

// Python version:
// numbers = [1, 2, 3, 4, 5]
// doubled = [x * 2 for x in numbers]
// total = sum(numbers)

// HyperCode version with spatial flow:
var numbers = [1, 2, 3, 4, 5]

// Print the list
print("Original list:")
print(numbers)

// Sum all elements
var total = numbers | sum
print("Total: " + total)

// Find maximum
var max_val = numbers | max
print("Maximum: " + max_val)

// Find minimum
var min_val = numbers | min
print("Minimum: " + min_val)

// Filter even numbers
var evens = numbers | filter(x -> x % 2 == 0)
print("Even numbers:")
print(evens)

// Map: double each element
var doubled = numbers | map(x -> x * 2)
print("Doubled:")
print(doubled)

// Chain operations with pipes
var result = numbers | filter(x -> x > 2) | map(x -> x * 10) | sum -> final
print("Filtered, mapped, and summed: " + final)

// Working with strings in lists
var names = ["Alice", "Bob", "Charlie"]
var upper_names = names | map(n -> n | uppercase)
print("Uppercase names:")
print(upper_names)

// Count elements
var count = names | length
print("Number of names: " + count)
