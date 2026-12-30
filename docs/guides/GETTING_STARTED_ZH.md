# HyperCode 入门指南 (Getting Started)

欢迎来到 HyperCode！这是一个专为神经多样性（Neurodivergent）开发者设计的编程语言，旨在通过空间逻辑（Spatial Logic）和极简语法，让编程更符合直觉。

## 🚀 快速开始 (3 分钟)

### 选项 1：快速安装 (推荐)
如果你使用 Windows，可以通过 PowerShell 一键安装：

```bash
iwr https://raw.githubusercontent.com/welshDog/hypercode/main/install.ps1 | iex
```

### 选项 2：手动安装
如果你更喜欢手动控制，请确保已安装 Python 3.10+：

```bash
# 克隆仓库
git clone https://github.com/welshDog/hypercode.git
cd hypercode

# 安装依赖
pip install -r requirements.txt

# 验证安装
python -m src.hypercode --version
```

## 💡 编写你的第一个程序

1. 创建文件 `hello.hc`：
```hypercode
"Hello, Neurodivergent World!" → output
print: output
```

2. 运行程序：
```bash
python -m src.hypercode hello.hc
```

## 🧠 核心概念

*   **HyperFocus**: 我们的核心生产力工具，旨在帮助你保持专注。
*   **空间逻辑 (Spatial Logic)**: 逻辑流从左至右，通过管道符 `|` 连接，符合非线性思维。
*   **研究层/记忆层 (Research/Memory Layers)**: HyperCode 包含强大的数据库与自动研究系统，用于管理你的知识图谱。

## 📚 更多资源
*   [英文 README](https://github.com/welshDog/HyperCode-V1/blob/main/README.md) - 获取完整文档与贡献指南。
*   [CONTRIBUTING.md](https://github.com/welshDog/HyperCode-V1/blob/main/CONTRIBUTING.md) - 了解如何参与社区贡献。

---
*Built with ❤️ by neurodivergent developers, for neurodivergent developers.*
