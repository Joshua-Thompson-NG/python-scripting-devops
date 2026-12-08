#!/usr/bin/env python3
"""
Organises a messy folder by type
Example usage:
    python organiser.py --source /path/to/source
"""

import argparse
import shutil
import sys
from pathlib import Path

CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Archives": [".zip", ".rar", ".tar"],
    "Scripts": [".py", ".js", ".sh"],
}

def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description="Organises a messy folder by type.")
    parser.add_argument("--source", required=False, help="Path to the source folder.")
    # If empty, use the current working directory as the default source folder
    parser.set_defaults(source=str(Path.cwd()))
    return parser.parse_args()

def organise(source: Path | None) -> None:
    target_dir = source if source else Path.cwd()

    for item in target_dir.iterdir():
        if item.is_file():
            ext = item.suffix.lower()
            destination_name = "Others"

            for c, exts in CATEGORIES.items():
                if ext in exts:
                    destination_name = c
                    break

            dest_folder = target_dir / destination_name
            dest_folder.mkdir(exist_ok=True)

            shutil.move(str(item), str(dest_folder / item.name))

def main() -> int:
    args = parse_args()
    if not args.source:
        organise(None)
    else:
        organise(Path(args.source))
        return 1
    if not Path(args.source).exists():
        print(f"Error: The source path '{args.source}' does not exist.")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(main())


