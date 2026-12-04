#!/usr/bin/env python3
"""
Counts lines, words and bytes.
Example usage:
    ./wc_lite.py --lines --words file1.txt file2.txt
    cat file | ./wc_lite.py -l

"""

import argparse
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description="Counts lines, words and bytes.")
    parser.add_argument('--lines', '-l', action='store_true', help='Count lines.')
    parser.add_argument('--words', '-w', action='store_true', help='Count words.')
    parser.add_argument('--bytes', '-c', action='store_true', help='Count bytes.')
    parser.add_argument('files', nargs='*', help='Files to process.')
    return parser.parse_args()

def count_lines(file_path: Path) -> int:
    """Count the number of lines in a file."""
    with file_path.open('r', encoding='utf-8') as f:
        return sum(1 for _ in f)

def count_words(file_path: Path) -> int:
    """Count the number of words in a file."""
    with file_path.open('r', encoding='utf-8') as f:
        return sum(len(line.split()) for line in f)

def count_bytes(file_path: Path) -> int:
    """Count the number of bytes in a file."""
    return file_path.stat().st_size


def count_stdin(count_lines_flag: bool, count_words_flag: bool, count_bytes_flag: bool) -> tuple[int, int, int]:
    """Count selected metrics from standard input."""
    data = sys.stdin.buffer.read()
    text = data.decode('utf-8') if count_lines_flag or count_words_flag else ''
    lines = sum(1 for _ in text.splitlines(keepends=True)) if count_lines_flag else 0
    words = len(text.split()) if count_words_flag else 0
    byte_count = len(data) if count_bytes_flag else 0
    return lines, words, byte_count


def main() -> int:
    args = parse_args()
    failed = False
        

    if not args.files:
        lines, words, byte_count = count_stdin(args.lines, args.words, args.bytes)
        print(
            f"{lines if args.lines else ''}\t"
            f"{words if args.words else ''}\t"
            f"{byte_count if args.bytes else ''}\tstandard input"
        )
        return 0

    for file_path in args.files:
        path = Path(file_path)
        if not path.is_file():
            print(f"wc_lite: {file_path}: No such file or directory.", file=sys.stderr)
            failed = True
            continue

        lines = words = bytes = 0
        lines = count_lines(path)
        words = count_words(path)
        bytes = count_bytes(path)

        if not (args.lines or args.words or args.bytes):
            print(f"{lines}\t{words}\t{bytes}\t{file_path}")
        else:
            if args.lines:
                print(f"{lines}\t", end='')
            if args.words:
                print(f"{words}\t", end='')
            if args.bytes:
                print(f"{bytes}\t", end='')

    return 0 if not failed else 1

if __name__ == "__main__":
    sys.exit(main())