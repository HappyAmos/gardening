# Contributing to Gardening

Thank you for your interest in contributing! This document outlines the local setup, quality checks, branching model, and release workflow for `HappyAmos/gardening`.

## Local Setup

1. Clone the repository and switch to the active integration branch (`dev`):

   ```bash
   git clone https://github.com/HappyAmos/gardening.git
   cd gardening
   git checkout dev
   ```

2. Ensure you have `make`, `python3`, and `shellcheck` installed so you can run the local verification suite.

## Running Checks Locally

Before committing or opening a pull request, run the unified check command:

```bash
make check
```

This runs the same checks executed in GitHub Actions CI:

- **Linting (`make lint`):** ShellCheck on all shell scripts and Markdown structure checks.
- **Validation (`make test`):** Internal Markdown link/anchor verification and `assets/` reference checks.
- **Hygiene (`make audit`):** Secret/path hygiene checks and oversized binary asset checks.

## Branching & Release Cycle

This repository follows a strict PR-only two-branch model (plus an optional experimental sandbox):

- **`main`** — Stable release branch. Strictly tracks published `v*.*.*` releases. Direct pushes are blocked.
- **`dev`** — Active integration branch. All feature, fix, documentation, and dependency PRs target `dev`. Direct pushes are blocked.
- **`exp`** — Experimental sandbox branch for prototypes that may never land in `dev` or `main`.

### Branch Naming

Create descriptive branches from up-to-date `origin/dev`:

- `feat/<topic>` — New plant profiles, guides, or major sections
- `fix/<topic>` — Corrections to planting data, broken links, or typos
- `docs/<topic>` — Governance, README, or documentation improvements
- `chore/<topic>` — CI, tooling, or maintenance updates

### Commit Messages

Use clear, concise [Conventional Commits](https://www.conventionalcommits.org/) style messages (e.g., `feat: add strawberry growing guide`, `fix: correct basil germination days`, `docs: update README badges`, `chore: pin workflow actions`).

### Pull Request Workflow

1. Create a branch from up-to-date `origin/dev`.
2. Make your changes and run `make check` locally until it passes with zero warnings or errors.
3. Push your branch and open a pull request targeting **`dev`** (never `main`).
4. Include `Closes #<issue-number>` in the PR description if it resolves a GitHub Issue.
5. Wait for all required CI checks to pass, then squash-merge into `dev`.

### Releases

- Versioning follows [Semantic Versioning](https://semver.org/).
- Notable changes are tracked in [CHANGELOG.md](CHANGELOG.md).
- An automated weekly Friday release workflow inspects `dev` for user-facing changes (`feat`, `fix`, `perf`, `refactor`) since the latest tag and opens a `release/vX.Y.Z` PR into `main` for review. Merging that PR tags `vX.Y.Z` and publishes the GitHub Release.
