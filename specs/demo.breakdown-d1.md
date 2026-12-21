# demo — Negaforge scratch · Work breakdown: D1 whisper

| | |
|---|---|
| Spec | [D1 scratch demo](https://github.com/ncbt/negaforge-scratch/blob/main/specs/demo.breakdown-d1.md) |
| Labels | `stage:D1` |

## D1-1 · Add a whisper option to greet

**Why:** Add a small CLI change to exercise the first bead-to-PR run.

**Effort:** S · **Depends on:** —.

Scope:
- Add `--whisper` to the `greet` CLI. It prints the existing greeting in lower case.
- Make `--whisper` and `--shout` mutually exclusive.
- Add tests in `tests/test_greet.py` for the lower-case output and the conflicting flags.

Acceptance:
- [ ] `uv run greet --whisper Ada` prints `hello, ada!`.
- [ ] Combining `--whisper` and `--shout` exits with an argument error.
- [ ] `uv run pytest -q` passes.

---

## D1-2 · Document the whisper option

**Why:** Show how to use the option after the CLI change is available on main.

**Effort:** S · **Depends on:** D1-1.

Scope:
- Add a `--whisper Ada` example and expected output to the Use section of `README.md`.
- Mention that `--whisper` and `--shout` cannot be combined.

Acceptance:
- [ ] The README example matches the merged CLI behavior.
- [ ] `uv run pytest -q` passes.
