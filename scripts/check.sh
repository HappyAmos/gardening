#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

run_lint() {
  echo "==> Running ShellCheck..."
  shellcheck scripts/*.sh
}

run_test() {
  echo "==> Running Markdown, link, asset & invariant checks..."
  python3 scripts/validate_docs.py
}

run_audit() {
  echo "==> Running repository hygiene audit..."
  python3 scripts/validate_docs.py --audit-only
}

case "${1:-check}" in
  lint)
    run_lint
    ;;
  test)
    run_test
    ;;
  audit)
    run_audit
    ;;
  check)
    run_lint
    run_test
    run_audit
    ;;
  *)
    echo "Usage: $0 [check|lint|test|audit]" >&2
    exit 2
    ;;
esac
