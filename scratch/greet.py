"""`greet`: say hello."""

import argparse


def greet(name: str = "world") -> str:
    return f"Hello, {name}!"


def _positive_int(value: str) -> int:
    try:
        n = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"invalid int value: {value!r}") from None
    if n < 1:
        raise argparse.ArgumentTypeError(f"must be at least 1, got {n}")
    return n


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="greet", description="Say hello.")
    parser.add_argument("name", nargs="?", default="world", help="who to greet (default: world)")
    style = parser.add_mutually_exclusive_group()
    style.add_argument("--shout", action="store_true", help="print the greeting in upper case")
    style.add_argument("--whisper", action="store_true", help="print the greeting in lower case")
    parser.add_argument("--times", type=_positive_int, default=1, metavar="N", help="print the greeting N times (default: 1, minimum: 1)")
    args = parser.parse_args(argv)
    message = greet(args.name)
    if args.shout:
        message = message.upper()
    elif args.whisper:
        message = message.lower()
    for _ in range(args.times):
        print(message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
