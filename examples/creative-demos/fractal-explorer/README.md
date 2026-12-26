# 🌀 HyperCode Fractal Explorer

Fractal Explorer illustrates how to draw the Mandelbrot set on a canvas.

## 🚀 Getting Started

From the root of your HyperCode checkout, open the example directory.

```sh
cd examples/creative-demos/fractal-explorer
```

This directory contains two source files and has no local npm scripts.

- [`index.html`](index.html) defines the `fractalCanvas` element and references `fractal.hc`.
- [`fractal.hc`](fractal.hc) contains the HyperCode source, including the renderer and keyboard handlers.

The page references a HyperCode module directly. A browser needs a compatible
loader or build step to run it.

## 🔎 Follow a Frame

Start with `Mandelbrot.computePoint` to see how the iteration count is calculated.
Then follow `FractalRenderer` to see how the code draws the image. The keyboard
handler near the end of the file uses the arrow keys to pan, `+` and `-` to zoom,
and `r` to reset the view.

## 📚 Learn More

- [HyperCode Documentation](../../../docs/README.md)
- [Fractal Mathematics](https://en.wikipedia.org/wiki/Fractal)
- [WebGL Guide](https://webglfundamentals.org/)

## 🤝 Contributing

Contributions are welcome! Please read our [Contributing Guide](../../../CONTRIBUTING.md) to get started.

## 📄 License

This project is [MIT licensed](../../../LICENSE).
