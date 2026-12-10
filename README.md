# ai-serve-sd

An image plugin for [ai-serve](https://github.com/geonom/ai-serve): pictures from descriptions with
**Iris-3B Turbo** (Apache-2.0, pixel-space, 4 steps, no CFG) through
[stable-diffusion.cpp](https://github.com/leejet/stable-diffusion.cpp)'s `sd-server`. Small and quick to set up.
In our tries English lettering in images came out clean; German words lost letters and umlauts ("Liebe" → "Libe").

## Install

In ai-serve: Apps & Services → **Plugins** → *Images (Iris)* → Install, or

```bash
./ai-serve plugin add https://github.com/geonom/ai-serve-sd
cd plugins/ai-serve-sd && ./setup.sh --models
```

`./setup.sh` makes the plugin's Python environment and downloads the prebuilt stable-diffusion.cpp for this machine
(macOS arm64: Metal; Linux x86_64: Vulkan when available, else CPU), every file checked against its sha256;
`--models` also fetches Iris and its text encoder from Hugging Face.

## What it offers

The `image` capability (`llama-serve.service.json`): a catalog (`iris-turbo`, aliases `iris`, `iris-3b-turbo`) and
OpenAI-style `/v1/images/generations` with `aspect_ratio` and `seed`. ai-serve starts it on demand and asks its GPU
manager before loading; `sd-server` is stopped again after five idle minutes.

## Example

Made on 2026-12-06 through ai-serve's gateway on a Linux machine with an RTX 3090. Kernweiß, a vegan cheesecake bakery, is made up (it is the company in the tasks of ai-serve's benchmark). Times are from request to answer, loading the model included where it wasn't loaded yet.

*A lemon and poppy seed cheesecake on a cake stand, watercolour illustration* (seed 5, 13.2 s)

![A lemon and poppy seed cheesecake as a watercolour](docs/examples/iris.webp)

## Status

- **Linux (NVIDIA):** a clean setup with the Vulkan build.
- **Mac (Apple Silicon, M5 Pro 24 GB):** 1024×1024 in ~24 s (first ~50 s), ~6.4 GB.
- **Not tried:** CPU-only machines, AMD.

## Tests

`./setup.sh && .venv/bin/python -m pytest -q` -- no GPU or model needed.

Licence: AGPL-3.0 (this plugin); Iris-3B Turbo: Apache-2.0; stable-diffusion.cpp: MIT.
