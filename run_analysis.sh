#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

if ! command -v uv >/dev/null 2>&1; then
  echo "uv is required. Install it: https://docs.astral.sh/uv/getting-started/installation/" >&2
  exit 127
fi

uv run --locked --no-dev python scripts/validate_data.py
uv run --locked --no-dev python scripts/generate_summary.py
