# AGENTS.md — negaforge-scratch

A tiny uv package (`scratch/greet.py`) that Negaforge uses to try its own changes on a real repo.

## Build and test

```sh
uv sync --locked
uv run pytest -q        # must stay green
uv run greet Ada
```

## How work is done

- One bead → one branch → one small PR. Build only what the bead asks for.
- Keep it tiny: no new dependencies.
- Every behaviour change gets a test in `tests/`.
- Never commit credentials.
