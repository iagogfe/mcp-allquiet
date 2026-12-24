#!/usr/bin/env bash
# Lib com CLI, sem runtime para subir: verify = lint, tipos, testes e um uso real do wheel
# (instalado fora do projeto, falando MCP por stdio). Nunca toca a API real do All Quiet.
set -euo pipefail

cd "$(dirname "$0")/.."
dist="$(mktemp -d)"
trap 'rm -rf "$dist"' EXIT

step() {
    local name="$1"
    shift
    echo "== $name"
    "$@" || {
        echo "FAIL: $name"
        exit 1
    }
}

step "dependencias" uv sync --locked
step "lint" uv run ruff check
step "formatacao" uv run ruff format --check
step "tipos" uv run ty check
step "testes" uv run pytest -q
step "build" uv build --wheel --out-dir "$dist"
step "uso real do wheel" uv run --no-project --isolated --with "$dist"/*.whl \
    python scripts/verify_smoke.py

echo "PASS"
