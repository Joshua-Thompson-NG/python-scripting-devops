#!/usr/bin/env python3
"""Counts lines, words, and bytes of input"""

import argparse
import sys
from pathlib import Path


def parse_args(argv=None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Counts lines, words, and bytes of input")

    parser.add_argument(
        "files",nargs="+", type="Path", help="Path to the file to be counted.")
    args = parser.parse_args(argv)
    if args.files is not None:
        data = args.input
    elif not sys.stdin.isatty():
        data = sys.stdin.read().strip()
    return args
    

def main(argv=None) -> int:
    args = parse_args(argv)
    failed = False # Check that no file failed

    
    


    for file_path in data:
        if not file_path.exists():
            print("Error: {file_path} does not exist.", file=sys.stderr)
            failed = True
            continue
        if not file_path.is_file():
            print(f"Error: {file_path} is not a file.", file=sys.stderr)
            failed = True
            continue

        




if __name__ == "__main__":
    sys.exit(main())
