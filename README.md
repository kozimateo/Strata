![Deepcore](docs/cover.svg)

# Deepcore

**Run large AI models on your own computer.** Chat, write code and work with images locally, with no API keys and nothing leaving your machine.

## What you get

- **A desktop app and a terminal app.** Install, pick a model and start chatting, or run everything from the command line.
- **Models that fit everyday hardware.** Curated model packs start on a 6 GB graphics card or a Mac with 16 GB of memory, and run faster with more.
- **The right engine for your machine.** On first start the app downloads the engine that matches your graphics card.
- **Connect your tools.** `connect` prints setup steps for coding agents and chat apps that speak the OpenAI-compatible API.

## Install

Deepcore is built from this repository. Until our own releases are published, use the upstream installers (same code base, original branding):

```sh
# macOS / Linux
curl -fsSL https://github.com/Niko1221/Strata/releases/latest/download/install.sh -o install.sh && sh install.sh
```

```powershell
# Windows PowerShell
irm https://github.com/Niko1221/Strata/releases/latest/download/install.ps1 | iex
```

Read any install script before you run it. Desktop installers are on the [releases page](https://github.com/Niko1221/Strata/releases/latest).

## Guides

[Installing](docs/INSTALL.md) · [Troubleshooting](docs/TROUBLESHOOTING.md) · [How it works](docs/HOW_IT_WORKS.md) · [Connecting apps](docs/TERMINAL_LAUNCH.md) · [Privacy](docs/SAFETY.md)

## Part of Black Star

Deepcore is one of the Black Star open tools, alongside [Tierload](https://github.com/kozimateo/magnitude) and [Convoy](https://github.com/kozimateo/orca).

## License

MIT. Based on Strata; see [LICENSE](LICENSE). Model licences are listed in [How it works](docs/HOW_IT_WORKS.md#credits).
