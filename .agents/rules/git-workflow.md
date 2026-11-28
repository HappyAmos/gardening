# Git Workflow Rules

This repository enforces a strict **PR-only `dev` -> `main` two-branch model** (`GH013`) with zero check bypasses.

## Branch Architecture

- **`main`** — Stable release branch. Strictly tracks published `v*.*.*` releases and serves as the default branch for `git clone`. Direct pushes are blocked for everyone (including admins).
- **`dev`** — Active integration branch. All feature, fix, documentation, and Dependabot PRs merge into `dev`. Direct pushes are blocked for everyone (including admins).
- **`exp`** — Experimental sandbox branch for prototypes that may never land in `dev` or `main`. Protected against deletion and force-push only (no required CI checks; not targeted by Dependabot).
  - *Git ref note:* Because a branch named `exp` exists, name experimental topic branches `exp-<topic>` (never `exp/<topic>`).

## Standard PR Lifecycle

1. Create a descriptive branch (`feat/...`, `fix/...`, `docs/...`, `chore/...`) from up-to-date `origin/dev`:
   ```bash
   git fetch origin
   git checkout -b <type>/<topic> origin/dev
   ```
2. Run the full local pre-commit verification suite and ensure zero warnings or errors:
   ```bash
   make check
   ```
3. Commit changes and push to origin:
   ```bash
   git push -u origin <type>/<topic>
   ```
4. Open a pull request targeting **`dev`** (include `Closes #<n>` for any resolved GitHub Issues):
   ```bash
   gh pr create --base dev --head <type>/<topic> --title "<title>" --body "<summary>"
   ```
5. Watch all required CI checks until every check is green:
   ```bash
   gh pr checks <PR> --watch --interval 15
   ```
   *(For automated Release PRs opened by `GITHUB_TOKEN`, run `gh pr close <PR> && gh pr reopen <PR>` with a user token to trigger required `pull_request` checks.)*
6. Squash-merge and fast-forward local `dev`:
   ```bash
   gh pr merge <PR> --squash --delete-branch
   git checkout dev && git pull --ff-only origin dev
   ```

## Base Branch Drift

If `origin/dev` advances while a PR is open:
1. Rebase onto `origin/dev`: `git fetch origin && git rebase origin/dev`
2. Push safely: `git push --force-with-lease`
3. Re-verify all required CI checks before merging.

## Large Binary Asset Push Hygiene

Before pushing binary assets (photos, diagrams, videos):
1. Inspect unpushed blobs:
   ```bash
   git rev-list --objects origin/dev..HEAD
   ```
2. Never push superseded large binaries or blobs > 100 MB.
3. Squash intermediate asset commits so only the final optimized asset is uploaded.

## Zero Check-Bypass Policy

Never use `git commit --no-verify`, `git push --no-verify`, or `gh pr merge --admin`, and never weaken or disable failing checks to force a green build. Fix the root cause.
