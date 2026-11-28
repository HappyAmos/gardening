# Repository Invariants

## 1. User Request Sanity & Clarification Gate

Halt and ask the user for clarification before acting on ambiguous, contradictory, or counterproductive instructions, or before making destructive or irreversible changes.

## 2. Mandatory Git PR & CI Workflow

Follow `.agents/rules/git-workflow.md` for all changes:
- Strictly use the PR-only `dev` -> `main` workflow.
- Never push directly to `main` or `dev`.
- Never use `--no-verify`, `--admin`, or weaken failing checks to bypass CI or branch protection.

## 3. Testing, Audit & Code Quality Invariants

Before committing or pushing, run the unified local verification suite and confirm zero warnings or errors:

```bash
make check
wc -c .agents/rules/invariants.md
```

- `make check` runs `make lint` (`shellcheck`), `make test` (Markdown link/asset & badge-to-workflow parity validation), and `make audit` (secrets, path hygiene, oversized asset check).
- Keep `.agents/rules/invariants.md` strictly **<= 24,000 bytes**; move deep reference material to `.agents/skills/gardening-developer/SKILL.md`.
- **Bug-Fix Reproduction & Cross-View Parity Gate:** Before fixing or closing a bug issue, reproduce the exact reported symptom against unmodified default content/state in a failing check or test; when two views render the same value (e.g., the Quick Reference table and individual plant sections in `plants.md`), assert parity across all items.

## 4. Secrets & Path Hygiene

- Never commit `.env` files, API keys, tokens, credentials, personal hostnames, or hardcoded absolute user paths.
- Use relative paths, environment variables, or dynamic path resolution in scripts and documentation.

## 5. GitHub Issues Task Execution & Lifecycle

- Use the GitHub Issue tracker (`gh issue list`, `gh issue view <n>`, `gh issue comment <n>`) as the authoritative backlog. Do **not** create local `TODO.md` or `DONE.md` files.
- Complete each issue end-to-end (verification, PR to `dev`, CI green, squash-merge, sync `dev`) before starting the next, and include `Closes #<n>` in the PR body.
- Follow task precedence when issues conflict:
  `CRITICAL` / `CRITICAL BUG` > `BUG` > `RESPONSIVENESS` > `UI` > `FEATURE` > `REQUEST` > `RESEARCH`.

## 6. Project-Specific Invariants

- **License & Media Ownership:** All text and original photographs in `assets/` are licensed under `CC BY-NC-SA 4.0`. Do not add third-party copyrighted images without compatible licensing and attribution.
- **Badge-to-Workflow Parity:** Every GitHub Actions workflow badge in `README.md` must match an existing `.github/workflows/*.yml` file.
- **Single Source of Rules:** Keep all AI agent rules and skills under `.agents/`; do not create a duplicate root `AGENTS.md`.
