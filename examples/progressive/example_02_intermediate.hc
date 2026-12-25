// example_02_intermediate.hc — функции, цикл, условие
fn double(n) {
  return n * 2;
}

var i = 0;
while (i < 5) {
  if (double(i) > 4) {
    print("big: " + double(i));
  }
  i = i + 1;
}
