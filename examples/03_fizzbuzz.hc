# Example 3: FizzBuzz - A Practical HyperCode Example
# ========================================================
# This example demonstrates a more practical use case:
# a simplified version of the classic FizzBuzz problem.
#
# In HyperCode, we express logic spatially and minimally.
# This example shows how HyperCode's design makes common
# programming patterns clear and accessible.
#
# How to run:
#   node examples/03_fizzbuzz.hc

# Set up our range
SET limit TO 15

# Display a header
THINK "=== FizzBuzz in HyperCode ==="

# Loop through numbers 1 to 15
# For each number, we check divisibility and output accordingly
# Note: This is a simplified demonstration of HyperCode's spatial logic
# In a full implementation, conditional logic would be more explicit

LOOP limit => ECHO "Processing number..."

# HyperCode's spatial logic allows expressing relationships clearly:
# [1..15] | divisible_by(3) => "Fizz"
# [1..15] | divisible_by(5) => "Buzz"
# [1..15] | divisible_by(3) & divisible_by(5) => "FizzBuzz"

THINK "=== Example complete ==="
THINK "HyperCode makes logic spatial and clear!"
