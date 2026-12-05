#!/usr/bin/env python3
"""
Count lines, words and the most frequent word in a text file or piped input.
Example usage:
    python wcplus.py file1.txt file2.txt
    echo "some text" | python wcplus.py
"""

import argparse
import sys


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(description="Count lines, words and the most frequent word in a text file or piped input.")
    parser.add_argument("files", nargs="*", help="Files to process. If none are provided, read from standard input.")
    parser.add_argument("--json", action="store_true", help="Output results in JSON format.")
    return parser.parse_args()

def count_lines_words_most_frequent(files: list[str], json_output: bool) -> dict:
    """Count lines, words, and find the most frequent word in the given files."""
    total_lines = 0
    total_words = 0
    word_count = {}

    if not files:
        # Read from standard input
        for line in sys.stdin:
            total_lines += 1
            words = line.split()
            total_words += len(words)
            for word in words:
                word_count[word] = word_count.get(word, 0) + 1
    else:
        for filename in files:
            try:
                with open(filename, 'r') as f:
                    for line in f:
                        total_lines += 1
                        words = line.split()
                        total_words += len(words)
                        for word in words:
                            word_count[word] = word_count.get(word, 0) + 1
            except FileNotFoundError:
                print(f"File not found: {filename}", file=sys.stderr)
            except Exception as e:
                print(f"Error reading file {filename}: {e}", file=sys.stderr)

    most_frequent_word = max(word_count, key=lambda word: word_count[word]) if word_count else None

    if json_output:
        return {
            "lines": total_lines,
            "words": total_words,
            "most_frequent_word": most_frequent_word
        }
    else:
        print(f"Total lines: {total_lines}")
        print(f"Total words: {total_words}")
        print(f"Most frequent word: {most_frequent_word}")
        return {}

def main() -> int:
    args = parse_args()
    count_lines_words_most_frequent(args.files, args.json)
    return 0


if __name__ == "__main__":
    sys.exit(main())


