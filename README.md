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

## Examples

Made through ai-serve's gateway on a Linux machine with an RTX 3090 (the watercolour on 2026-12-06, the others on
2026-12-10). Kernweiß, a vegan cheesecake bakery, is made up (it is the company in the tasks of ai-serve's
benchmark). Times are from request to answer, loading the model included where it wasn't loaded yet. Each picture
1024×1024, 4 steps.

<table>
<tr>
<td width="50%" valign="top"><img src="docs/examples/iris.webp" alt="A lemon and poppy seed cheesecake as a watercolour"><br>
<sub><i>A lemon and poppy seed cheesecake on a cake stand, watercolour illustration</i> (seed 5, 13.2 s)</sub></td>
<td width="50%" valign="top"><img src="docs/examples/iris-photo.webp" alt="A photo of a slice of blueberry cheesecake on a white plate on a wooden table"><br>
<sub><i>Product photo: a slice of vegan blueberry cheesecake on a white plate, wooden table, soft daylight, shallow depth of field</i> (seed 7, 9.9 s)</sub></td>
</tr>
<tr>
<td width="50%" valign="top"><img src="docs/examples/iris-sign-en.webp" alt="A chalkboard sign reading FRESH CHEESECAKE TODAY"><br>
<sub><i>A chalkboard sign outside a small bakery, written in white chalk: "FRESH CHEESECAKE TODAY"</i> (seed 5, 3.9 s) -- English lettering came out as asked.</sub></td>
<td width="50%" valign="top"><img src="docs/examples/iris-sign-de.webp" alt="A chalkboard sign reading Frischer Käsekuchen, the ä drawn with a curved mark instead of two dots, a full stop added"><br>
<sub><i>The same sign with "Frischer Käsekuchen"</i> (seed 5, 3.8 s) -- the ä got a curved mark instead of two dots, and a full stop was added: German lettering is where Iris is weak.</sub></td>
</tr>
</table>

## Status

- **Linux (NVIDIA):** a clean setup with the Vulkan build.
- **Mac (Apple Silicon, M5 Pro 24 GB):** 1024×1024 in ~24 s (first ~50 s), ~6.4 GB.
- **Not tried:** CPU-only machines, AMD.

## Tests

`./setup.sh && .venv/bin/python -m pytest -q` -- no GPU or model needed.

Licence: AGPL-3.0 (this plugin); Iris-3B Turbo: Apache-2.0; stable-diffusion.cpp: MIT.
