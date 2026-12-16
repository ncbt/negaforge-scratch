# negaforge-scratch

A tiny package where [Negaforge](https://github.com/ncbt/negaforge) tries tracker changes before they reach
real projects. Its work items are beads with the prefix `ns`.

## Use

```sh
uv sync
uv run greet          # Hello, world!
uv run greet Ada      # Hello, Ada!
uv run greet --shout Ada  # HELLO, ADA!
```

## Test

```sh
uv run pytest -q
```
