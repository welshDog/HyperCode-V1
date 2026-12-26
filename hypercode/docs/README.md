# 🚀 hypercode

> **🌟 [Our Vision & Mission →](VISION.md)** - Understand the philosophy and future of
> HyperCode

HyperCode: Neurodivergent-First Programming Language with AI Compatibility

## ✨ Features

- **Neurodivergent-First Design**: Built with accessibility in mind
- **AI Compatibility**: Seamless integration with LLMs
- **Multi-Backend**: Compile to various targets (Python, JavaScript, WebAssembly, etc.)
- **Extensible**: Easy to add new language features and backends

## 🚀 Quick Start

Open [hello.hc](../../examples/hello.hc) and find this line:

```text
var result = (10 + 2) * 3
```

Which branch of `if result > 30` does the program take?
Add 10 and 2 first, then multiply 12 by 3. The result is 36.
Since 36 is greater than 30, the first branch contains the message `That's a big number!`.

To read the same example locally, use Git from a terminal:

```bash
git clone https://github.com/welshDog/HyperCode-V1.git
cd HyperCode-V1
git show HEAD:examples/hello.hc
```

This displays the source. You can follow the example without installing Python.

## 📚 Documentation

- [Language reference](../../docs/reference/LANGUAGE_REFERENCE.md)
- [Python dependencies](../requirements.lock) and [CLI entry point](../src/hypercode/__main__.py)
- [Known interpreter startup issue](https://github.com/welshDog/HyperCode-V1/issues/35)

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](../../docs/community/CONTRIBUTING.md) for
details.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](../LICENSE) file for
details.

## ♿ Accessibility Features

HyperCode is designed with neurodiversity in mind:

### Visual Design

- High contrast color schemes
- Dyslexia-friendly fonts (via IDE integration)
- Syntax highlighting optimized for color blindness

### Cognitive Features

- Predictable, consistent syntax
- Minimal cognitive load
- Clear error messages with visual aids

### Customization

- Adjustable font sizes
- Customizable keybindings
- Screen reader support

### Getting Help

- [Accessibility research and design checklist](../../docs/NeuroAccessibilityUX.md)
- Request accommodations via [Discord](https://discord.gg/hypercode)
