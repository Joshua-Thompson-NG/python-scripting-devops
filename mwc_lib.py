'''
Importable library for counting lines, words, and bytes from a file_path or text.
'''
from pathlib import Path


def count_lines_f(file_path: Path) -> int:
    with file_path.open("r", encoding="utf-8") as f:
        return sum(1 for _ in f)

def count_words_f(file_path: Path) -> int:
    with file_path.open("r", encoding="utf-8") as f:
        return sum(len(line.split()) for line in f)

def count_bytes_f(file_path: Path) -> int:
    byte_count = file_path.stat().st_size
    return byte_count

def count_f(file_path: Path):
    '''Returns a dictionary with the counts of lines, words, and bytes for a given file path.'''
    return {
        "lines": count_lines_f(file_path),
        "words": count_words_f(file_path),
        "bytes": count_bytes_f(file_path)
    }

# For text instead of file_paths themselves
def count_lines_l(text: str):
    return len(text.splitlines())

def count_words_l(text: str):
    return len(text.split())

def count_bytes_l(text: str):
    return len(text.encode("utf-8"))

def count_l(text):
    '''Returns a dictionary'''
    return {
        "lines": count_lines_l(text),
        "words": count_words_l(text),
        "bytes": count_bytes_l(text)
    }