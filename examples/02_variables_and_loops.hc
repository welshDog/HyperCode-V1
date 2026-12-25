# Example 2: Variables and Loops - Intermediate HyperCode
# ========================================================
# This example shows how to:
# - Set variables with SET ... TO ...
# - Use loops with LOOP ... => ...
# - Chain commands in a FLOW block
#
# How to run:
#   node examples/02_variables_and_loops.hc

# Set a variable
SET greeting TO "Hello, HyperCoder!"

# Display the greeting
THINK greeting

# Set a counter
SET count TO 5

# Loop and echo a message multiple times
LOOP count => ECHO "You belong here!"

# A FLOW block chains multiple commands together
FLOW [
  THINK "Flow block started",
  ECHO "Step 1: Variables set",
  ECHO "Step 2: Loops executed",
  ECHO "Step 3: Flow complete"
]
