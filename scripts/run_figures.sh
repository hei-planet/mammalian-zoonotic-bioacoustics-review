#!/usr/bin/env bash
set -euo pipefail

# Execute from any directory using the project's locked uv environment.
repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_root"

if ! command -v uv >/dev/null 2>&1; then
  echo "uv is required. Install it: https://docs.astral.sh/uv/getting-started/installation/" >&2
  exit 127
fi

echo "Exporting notebook figures using uv.lock"
uv run --locked --no-dev python scripts/export_notebook_figures.py "$@"

echo "Export complete."
