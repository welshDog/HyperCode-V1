// example_03_practical.hc — мини таск-менеджер
var tasks = [];

fn add_task(t) {
  tasks.push(t);
  print("added: " + t);
}

fn list_tasks() {
  var i = 0;
  while (i < tasks.len()) {
    print(i + ": " + tasks[i]);
    i = i + 1;
  }
}

add_task("write docs");
add_task("ship example");
list_tasks();
