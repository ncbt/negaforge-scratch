#!/usr/bin/env bash
# Negaforge worker bootstrap for negaforge-scratch (spec §6.2): run as the agent user in the checkout.
set -euo pipefail
uv sync --locked
uv run pytest -q
