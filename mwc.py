#!/usr/bin/env python3
"""
Imports from mwc_lib.py and uses them to count lines, words, and bytes in a file or text.
"""

import argparse
import sys

import mwc_lib


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description="Counts lines, words, and bytes in a file or text.")
    parser.add_argument("--file_path", type=str, help="Path to the file to count lines, words, and bytes.")
    parser.add_argument("--text", type=str, help="Text to count lines, words, and bytes.")
    return parser.parse_args()

def main() -> int:
    args = parse_args()
    if args.file_path is not None:
        file_path = args.file_path
        counts = mwc_lib.count_f(file_path)
        print(f"Counts for file '{file_path}':")
        print(f"Lines: {counts['lines']}")
        print(f"Words: {counts['words']}")
        print(f"Bytes: {counts['bytes']}")
    elif args.text is not None:
        text = args.text
        counts = mwc_lib.count_l(text)
        print("Counts for provided text:")
        print(f"Lines: {counts['lines']}")
        print(f"Words: {counts['words']}")
        print(f"Bytes: {counts['bytes']}")
    elif not sys.stdin.isatty():
        text = sys.stdin.read()
        counts = mwc_lib.count_l(text)
        print("Counts for standard input:")
        print(f"Lines: {counts['lines']}")
        print(f"Words: {counts['words']}")
        print(f"Bytes: {counts['bytes']}")
    else:
        print("Error: Provide a file path, text, or pipe input to count.")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())


