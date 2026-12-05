#!/usr/bin/env python3
"""
Verify that required environment variables are set.
Example usage:
    python envcheck.py --required-vars VAR1 VAR2 --required-programs program1 program2
"""

import argparse
import os
import shutil
import sys


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Verify that required environment variables are set.")
    parser.add_argument("--required-vars", nargs="*", default=[], help="List of required environment variables.")
    parser.add_argument("--required-programs", nargs="*", default=[], help="List of required programs.")
    return parser.parse_args()

def check_requirements(required_vars:list[str], required_programs:list[str]) -> bool:
    missing_vars = []
    missing_programs = []

    # Check env variables
    for var in required_vars:
        if not os.environ.get(var):
            missing_vars.append(var)

    # Check required programs
    for program in required_programs:
        if shutil.which(program) is None:
            missing_programs.append(program)


    # Report errors and so on
    if missing_vars or missing_programs:
        print("Environment check failed.", file=sys.stderr)
        if missing_vars:
            print(f"Missing required environment variables: {', '.join(missing_vars)}", file=sys.stderr)
        if missing_programs:
            print(f"Missing required programs: {', '.join(missing_programs)}", file=sys.stderr)
        return False

    print("Environment check passed.", file=sys.stderr)
    return True

def main() -> int:
    args = parse_args()
    if not check_requirements(args.required_vars, args.required_programs):  
        return 1 
    return 0


if __name__ == "__main__":
    sys.exit(main())


