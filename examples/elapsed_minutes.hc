// How long did the trip take from 23:48 to 00:23?
// Assume the trip lasts less than a day. Equal times mean zero minutes.
var start_hour = 23;
var start_minute = 48;
var end_hour = 0;
var end_minute = 23;

// Put both readings on the same scale before subtracting.
var minutes_per_hour = 60;
var start = start_hour * minutes_per_hour + start_minute;
var finish = end_hour * minutes_per_hour + end_minute;

// An earlier clock reading belongs to the next day.
if (finish < start) finish = finish + 24 * minutes_per_hour;
var elapsed = finish - start;
print("Travel time in minutes");
print(elapsed);

// Expected output
// Travel time in minutes
// 35
