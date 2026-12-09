#!/usr/bin/env bash
set -euo pipefail
# Structural gate only; semantic review remains mandatory.
cd "$(git rev-parse --show-toplevel)"
python3 scripts/docs_gate.py "${1:-origin/main}"
