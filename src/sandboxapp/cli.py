"""Command line entry point: `sandboxapp wordcount FILE` / `sandboxapp stats FILE`."""

import argparse
import sys
from pathlib import Path

from sandboxapp.textutils import word_count


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="sandboxapp")
    sub = parser.add_subparsers(dest="command", required=True)
    wc = sub.add_parser("wordcount", help="count words in a file")
    wc.add_argument("file")
    stats = sub.add_parser("stats", help="print words, lines, chars in a file")
    stats.add_argument("file")
    args = parser.parse_args(argv)

    if args.command == "wordcount":
        text = Path(args.file).read_text(encoding="utf-8")
        print(word_count(text))
        return 0
    if args.command == "stats":
        text = Path(args.file).read_text(encoding="utf-8")
        print(f"words: {word_count(text)}")
        print(f"lines: {len(text.splitlines())}")
        print(f"chars: {len(text)}")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
