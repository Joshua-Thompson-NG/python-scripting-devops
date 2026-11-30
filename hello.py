#!/usr/bin/env python3
"""Greets the user by name."""

import argparse
import sys


def parse_args(argv=None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Greet the user by name.")

    parser.add_argument("name", help="Name of the person to greet")
    parser.add_argument("--shout", action="store_true", 
                        help="Shout the greeting in uppercase")
    args = parser.parse_args(argv)
    return args

def main(argv=None) -> int:
    args = parse_args(argv)
    greeting = f"Hello, {args.name}"

    if args.shout:
        greeting = greeting.upper() + "!"
    print(greeting)
    return 1


if __name__ == "__main__":
    sys.exit(main())
