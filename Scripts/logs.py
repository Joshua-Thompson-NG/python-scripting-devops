#!/usr/bin/env python3
"""
Reads lines from stdin and prints lines containing error to stdout and print lines containing warning to stderr.
Example usage:
    cat app.log | ./logs.py > errors.txt 2> warnings.txt
"""

import argparse
import sys


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description="Reads lines from stdin and prints lines containing error to stdout and print lines containing warning to stderr.")
    parser.add_argument('--verbose', '-v', action='store_true', help='Enable verbose output.')
    return parser.parse_args()

def main() -> int:
    args = parse_args()
    result = False
    if args.verbose:
        print("Verbose output enabled.", file=sys.stderr)
    # Read lines from stdin and process them
    for line in sys.stdin:
        clean_line = line.rstrip('\r\n')
        line_ending = '\n' if line.endswith(('\n', '\r')) else ''
        if "ERROR" in clean_line:
            if args.verbose:
                print("Found an error line.", file=sys.stderr)
            print(clean_line, end=line_ending, file=sys.stdout)
            result = True
        elif "WARN" in clean_line:
            if args.verbose:
                print("Found a warning line.", file=sys.stderr)
            print(f"[warn] - {clean_line}", end=line_ending, file=sys.stderr)
            result = True
    return 1 if result else 0


if __name__ == "__main__":
    sys.exit(main())


