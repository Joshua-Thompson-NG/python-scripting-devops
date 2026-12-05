#!/usr/bin/env python3
"""
Search files or piped input for a given pattern and print matching lines.
Example usage:
    python greptile.py "search_pattern" file1.txt file2.txt
    echo "some text" | python greptile.py "text"@
"""

import argparse
import sys


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Search files or piped input for a given pattern and print matching lines.")
    parser.add_argument("pattern", help="The pattern to search for.")
    parser.add_argument("files", nargs="*", help="Files to search. If none are provided, read from standard input.")
    parser.add_argument("-l", "--line-numbers", action="store_true", help="Show line numbers in the output.")
    return parser.parse_args()

def search_files(pattern: str, files: list[str], line_numbers: bool) -> None:
    """Search the given files for the pattern and print matching lines."""
    if not files:
        # Read from standard input
        for line_num,line in enumerate(sys.stdin, start=1):
            if pattern in line:
                if line_numbers:
                    print(f"Stdin - {line_num}: {line}", end="")
                else:
                    print(f"Stdin - {line}", end="")
    else:
        for filename in files:
            try:
                with open(filename, 'r') as f:
                    for line_num, line in enumerate(f, start=1):
                        if pattern in line:
                            if line_numbers:
                                print(f"{filename} - {line_num}: {line}", end="")
                            else:
                                print(f"{filename} - {line}", end="")
            except FileNotFoundError:
                print(f"File not found: {filename}", file=sys.stderr)
            except Exception as e:
                print(f"Error reading file {filename}: {e}", file=sys.stderr)


def main() -> int:
    args = parse_args()

    search_files(args.pattern, args.files, args.line_numbers)
    return 0


if __name__ == "__main__":
    sys.exit(main())


