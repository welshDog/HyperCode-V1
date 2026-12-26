# 🎯 TaskMaster - A Neurodivergent-Friendly Task Manager

TaskMaster is a short example of how to create, complete, and filter tasks.
All the code is in [`src/task_manager.hc`](src/task_manager.hc).

## 🚀 Getting Started

From the root of your HyperCode checkout, open the example directory.

```sh
cd examples/sample-apps/taskmaster
```

Read `main()` at the end of `src/task_manager.hc` first. This directory has no
`package.json`, so you can follow the example without installing npm packages.

## 🔎 Follow a Task

1. `main()` calls `addTask` three times. The first task, **Learn HyperCode**, has high priority.
2. `completeTask` marks that task as complete using its ID.
3. `getTasksByPriority('high')` still includes **Learn HyperCode** because it
   checks only the priority. Completing a task leaves its priority unchanged.

## 🤝 Contributing

We welcome contributions! Please read our [Contributing Guide](../../../CONTRIBUTING.md) to get started.

## 📄 License

This project is [MIT licensed](../../../LICENSE).
