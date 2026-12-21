# negaforge-scratch

A tiny package where [Negaforge](https://github.com/ncbt/negaforge) tries tracker changes before they reach
real projects. Its work items are beads with the prefix `ns`.

## Use

```sh
uv sync
uv run greet          # Hello, world!
uv run greet Ada      # Hello, Ada!
uv run greet --shout Ada  # HELLO, ADA!
uv run greet --whisper Ada  # hello, ada!
uv run greet --times 3 Ada  # Hello, Ada! (three lines; N must be at least 1)
```

`--whisper` and `--shout` cannot be combined; using both is an error.

## Test

```sh
uv run pytest -q
```
