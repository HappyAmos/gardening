#!/usr/bin/env python3
"""Validate Markdown links, assets, README workflow badges, and repo hygiene."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
MAX_INVARIANTS_BYTES = 24_000
MAX_FILE_BYTES = 50 * 1024 * 1024  # 50 MiB

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
WORKFLOW_BADGE_RE = re.compile(
    r"https://github\.com/[^/]+/[^/]+/actions/workflows/([^/)\s]+)"
)
FORBIDDEN_PATH_RE = re.compile(r"/(?:home|Users)/[A-Za-z0-9._-]+/")
FORBIDDEN_FILENAMES = {".env", ".env.local"}
FORBIDDEN_SUFFIXES = {".pem", ".key"}

SKIP_DIRS = {".git", "node_modules", "__pycache__", ".pytest_cache"}


def iter_repo_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file():
            files.append(path)
    return sorted(files)


def strip_fenced_code(text: str) -> str:
    lines: list[str] = []
    in_fence = False
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if not in_fence:
            lines.append(line)
    return "\n".join(lines)


def check_docs() -> list[str]:
    errors: list[str] = []
    md_files = [p for p in iter_repo_files() if p.suffix.lower() == ".md"]

    for md_path in md_files:
        text = strip_fenced_code(md_path.read_text(encoding="utf-8"))
        for match in LINK_RE.finditer(text):
            raw_target = match.group(1).strip()
            if not raw_target or raw_target.startswith(
                ("#", "http://", "https://", "mailto:")
            ):
                continue
            target_no_title = raw_target.split()[0].strip("<>")
            target_path_str = target_no_title.split("#", 1)[0]
            if not target_path_str:
                continue
            resolved = (md_path.parent / unquote(target_path_str)).resolve()
            if not resolved.exists():
                rel_md = md_path.relative_to(ROOT)
                errors.append(
                    f"Broken relative link in {rel_md}: {target_path_str}"
                )

    readme = ROOT / "README.md"
    if readme.exists():
        readme_text = readme.read_text(encoding="utf-8")
        for match in WORKFLOW_BADGE_RE.finditer(readme_text):
            wf_name = match.group(1)
            wf_path = ROOT / ".github" / "workflows" / wf_name
            if not wf_path.exists():
                errors.append(
                    f"README.md references missing workflow: .github/workflows/{wf_name}"
                )

    invariants = ROOT / ".agents" / "rules" / "invariants.md"
    if invariants.exists():
        size = invariants.stat().st_size
        if size > MAX_INVARIANTS_BYTES:
            errors.append(
                f".agents/rules/invariants.md is {size} bytes (max {MAX_INVARIANTS_BYTES})"
            )

    return errors


def check_audit() -> list[str]:
    errors: list[str] = []
    for path in iter_repo_files():
        rel = path.relative_to(ROOT)
        if path.name in FORBIDDEN_FILENAMES or path.suffix.lower() in FORBIDDEN_SUFFIXES:
            errors.append(f"Forbidden secret/key file present: {rel}")

        size = path.stat().st_size
        if size > MAX_FILE_BYTES:
            errors.append(
                f"Oversized file ({size / (1024 * 1024):.1f} MiB > 50 MiB): {rel}"
            )

        if path.suffix.lower() in {".md", ".yml", ".yaml", ".sh", ".py", ".txt"}:
            content = path.read_text(encoding="utf-8", errors="replace")
            for idx, line in enumerate(content.splitlines(), start=1):
                if FORBIDDEN_PATH_RE.search(line):
                    errors.append(
                        f"Hardcoded user path in {rel}:{idx}"
                    )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate repository docs and hygiene.")
    parser.add_argument("--audit-only", action="store_true", help="Run hygiene audit only.")
    args = parser.parse_args()

    errors = check_audit() if args.audit_only else check_docs()
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    label = "Audit" if args.audit_only else "Docs & asset checks"
    print(f"OK: {label} passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
