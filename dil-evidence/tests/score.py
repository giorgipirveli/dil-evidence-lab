"""Offline exact-choice grader. Set a zero reward on invalid responses."""
import json
from pathlib import Path
import sys

KEY = json.loads(Path(__file__).with_name("key.json").read_text(encoding="utf-8"))

def unique(pairs):
    if len(pairs) != len(dict(pairs)):
        raise ValueError("Duplicate ID")
    return dict(pairs)

def score(raw):
    if len(raw) > 8192:
        return 0.0
    try:
        answer = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    except (ValueError, RecursionError):
        return 0.0
    if not isinstance(answer, dict) or answer.keys() != KEY.keys():
        return 0.0
    if any(x not in ("A", "B", "C") for x in answer.values()):
        return 0.0
    return sum(answer[k] == v for k, v in KEY.items()) / len(KEY)

if __name__ == "__main__":
    try:
        path = Path(sys.argv[1])
        if not path.is_file() or path.is_symlink():
            raise ValueError("Expected regular file")
        with path.open("rb") as stream:
            print(score(stream.read(8193)))
    except (IndexError, OSError, ValueError):
        print(0.0)
