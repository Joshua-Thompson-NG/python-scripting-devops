#!/usr/bin/env python3
"""One-line description of what script does."""

import argparse
import sys


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description="One-line description of what script does.")
    parser.add_argument('--verbose', '-v', action='store_true', help='Enable verbose output.')
    return parser.parse_args()

def main() -> int:
    args = parse_args()
    if args.verbose:
        print("Verbose output enabled.")
    
    return 0


if __name__ == "__main__":
    sys.exit(main())


