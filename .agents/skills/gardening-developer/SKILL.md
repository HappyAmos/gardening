---
name: gardening-developer
description: Core developer guidelines for gardening. Use when modifying Markdown
  documentation, plant reference notes, assets, scripts, CI workflows, or tests
  in this repository.
---

# Gardening Developer Skill

## Intent, Scope & Boundaries

- **Scope:** Maintaining Markdown gardening notes (`plants.md`, `README.md`, governance docs), original plant photography (`assets/`), validation scripts (`scripts/`), and GitHub Actions workflows (`.github/workflows/`).
- **Boundaries:**
  - Never push directly to `main` or `dev`; always branch from `origin/dev` and open a PR targeting `dev`.
  - Never commit secrets, personal hostnames, hardcoded absolute user paths, or oversized/superseded binary assets.
  - Do not add third-party images without compatible licensing (`CC BY-NC-SA 4.0`).

## Pre-Commit Verification Suite

Run the unified check command before committing (mirrors GitHub Actions CI):

```bash
make check
```

Individual targets:

- `make lint` — Runs `shellcheck` on `scripts/*.sh`.
- `make test` — Runs `python3 scripts/validate_docs.py` to verify relative Markdown links, `assets/` image references, `README.md` badge-to-workflow parity, and `.agents/rules/invariants.md` size limit (<= 24,000 bytes).
- `make audit` — Runs `scripts/check.sh audit` to verify secret/path hygiene and binary asset size limits.

## Architecture & Component Map

| Path | Purpose |
| :--- | :--- |
| `plants.md` | Primary gardening reference with Quick Reference table and plant profiles |
| `assets/` | Original plant photographs referenced from `plants.md` |
| `README.md` | Repository overview, status badges, usage, and links |
| `Makefile` | Unified local entrypoint (`make check`, `lint`, `test`, `audit`) |
| `scripts/check.sh` | Shell wrapper for linting, validation, and hygiene audits |
| `scripts/validate_docs.py` | Python validator for Markdown links, images, badges, and invariants size |
| `.github/workflows/` | SHA-pinned CI (`docs-check.yml`, `shellcheck.yml`) and release workflows (`release.yml`, `weekly-release.yml`) |
| `.agents/` | AI agent workflow rules and this developer skill |

## Dependency Hygiene & Conventions

- Keep tooling lightweight and dependency-free (`make`, `python3` stdlib, `shellcheck`).
- Pin all GitHub Actions in `.github/workflows/*.yml` to full 40-character commit SHAs with version comments (e.g., `# v7.0.1`).
- Dependabot targets `dev` weekly and groups GitHub Actions updates into a single PR.
- Keep `plants.md` Quick Reference table entries consistent with their corresponding plant profile sections.
