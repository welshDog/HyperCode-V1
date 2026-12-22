// One sensor spiked. Which reading is in the middle?
var first = 18;
var second = 91;
var third = 20;

// Begin with an actual reading so negative temperatures work too.
var lowest = first;
var highest = first;
if (second < lowest) lowest = second;
if (third < lowest) lowest = third;
if (second > highest) highest = second;
if (third > highest) highest = third;

// Subtract one copy of each extreme. This also works for ties.
var total = first + second + third;
var middle = total - lowest - highest;
print("Median temperature in degrees C");
print(middle);

// Expected output
// Median temperature in degrees C
// 20
