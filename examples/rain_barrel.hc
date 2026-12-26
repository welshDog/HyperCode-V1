// Rain falls before the garden is watered. All amounts are whole liters.
var capacity = 50;
var stored = 37;
var rainfall = 21;
var requested = 12;

// Water above the rim spills out before any can be drawn.
var collected = stored + rainfall;
var spilled = 0;
if (collected > capacity) spilled = collected - capacity;
var available = collected - spilled;

// If the garden needs more than we have, use only what remains.
var delivered = requested;
if (delivered > available) delivered = available;
var remaining = available - delivered;
print("Spilled, delivered, remaining (liters)");
print(spilled);
print(delivered);
print(remaining);

// Expected output
// Spilled, delivered, remaining (liters)
// 8
// 12
// 38
