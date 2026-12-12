"""Command line entry point: `sandboxapp wordcount FILE` / `sandboxapp stats FILE`."""

import argparse
import json
import sys
from pathlib import Path

from sandboxapp.textutils import word_count


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="sandboxapp")
    sub = parser.add_subparsers(dest="command", required=True)
    wc = sub.add_parser("wordcount", help="count words in a file")
    wc.add_argument("file")
    wc.add_argument("--json", action="store_true", help="print result as JSON")
    stats = sub.add_parser("stats", help="print words, lines, chars in a file")
    stats.add_argument("file")
    args = parser.parse_args(argv)

    if args.command == "wordcount":
        try:
            text = Path(args.file).read_text(encoding="utf-8")
        except (FileNotFoundError, IsADirectoryError):
            print(f"sandboxapp: no such file: {args.file}", file=sys.stderr)
            return 2
        count = word_count(text)
        if args.json:
            print(json.dumps({"words": count}))
        else:
            print(count)
        return 0
    if args.command == "stats":
        try:
            text = Path(args.file).read_text(encoding="utf-8")
        except (FileNotFoundError, IsADirectoryError):
            print(f"sandboxapp: no such file: {args.file}", file=sys.stderr)
            return 2
        print(f"words: {word_count(text)}")
        print(f"lines: {len(text.splitlines())}")
        print(f"chars: {len(text)}")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
