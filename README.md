# Gardening

[![Release](https://img.shields.io/github/v/release/HappyAmos/gardening?label=Release)](https://github.com/HappyAmos/gardening/releases/latest)
[![Docs & Asset Check](https://github.com/HappyAmos/gardening/actions/workflows/docs-check.yml/badge.svg)](https://github.com/HappyAmos/gardening/actions/workflows/docs-check.yml)
[![ShellCheck Lint](https://github.com/HappyAmos/gardening/actions/workflows/shellcheck.yml/badge.svg)](https://github.com/HappyAmos/gardening/actions/workflows/shellcheck.yml)
[![License: CC BY-NC-SA 4.0](https://img.shields.io/badge/License-CC_BY--NC--SA_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Personal gardening reference notes, planting charts, and original plant photography.

## Overview

This repository maintains structured Markdown reference notes for herbs, vegetables, and flowering plants in [plants.md](plants.md), paired with original photography stored in `assets/`.

## Features

- **Quick Reference Table:** At-a-glance planting depth, spacing, row spacing, germination time, and days to harvest in [plants.md](plants.md).
- **Plant Profiles:** Detailed growing notes, watering, sunlight, and companion/care tips organized alphabetically.
- **Original Photography:** High-resolution plant photos in `assets/`.
- **Automated Quality Checks:** Local and CI verification for Markdown formatting, internal links, asset references, and helper scripts.

## Prerequisites

To browse the notes, any Markdown viewer or GitHub itself is sufficient.

To run the local verification suite before opening a pull request:

- `make`
- `python3` (3.8+)
- `shellcheck`
- Optional: `node` / `npx` for `markdownlint-cli2`

## Installation

Clone the repository locally:

```bash
git clone https://github.com/HappyAmos/gardening.git
cd gardening
```

## Usage

Open [plants.md](plants.md) in your preferred Markdown reader, editor, or directly on GitHub to browse the quick reference table and individual plant guides.

## Development / Testing

Run the unified verification command (which mirrors GitHub Actions CI) before committing:

```bash
make check
```

Individual targets are also available:

- `make lint` — Run Markdown and ShellCheck linters.
- `make test` — Validate internal Markdown links, image references, and repository hygiene.
- `make audit` — Check for secret/path hygiene and oversized unoptimized assets.

## Contributing

Contributions, corrections, and gardening tips are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for the branching model (`dev` -> `main`), commit conventions, and pull request workflow.

Please also review our [Code of Conduct](CODE_OF_CONDUCT.md) and [Accessibility Guidelines](ACCESSIBILITY.md).

## Security

If you discover a security concern (for example, accidental exposure of sensitive metadata or workflow vulnerabilities), please follow the private reporting instructions in [SECURITY.md](SECURITY.md).

## License

Copyright (c) 2025-2026 Andrew Diamond.

This work (including text and original photographs) is licensed under the **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)** license. See [LICENSE](LICENSE) for the full license text.
