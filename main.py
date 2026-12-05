#!/usr/bin/env python3
"""Write the entry line for the make.fun bounty.

The program writes one line of text to the output path and exits 0.
Pure standard library only; deterministic output.
"""

import os

LINE = "I did add a WHERE clause. It said WHERE 1=1. I wrote it at 2 a.m., and prod took me at my word."


def _targets():
    """Collect every output path the run should write to.

    Paths are deduplicated so the same file is never written twice, and
    an ENTRY_OUT value that already names the entry file itself is used
    as-is instead of gaining a second ``entry.txt`` segment.
    """
    seen = set()
    paths = []
    for candidate in ["/output/entry.txt"]:
        _add_path(paths, seen, candidate)
    for var in ("ENTRY_OUT", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            if os.path.basename(value) == "entry.txt":
                _add_path(paths, seen, value)
            else:
                _add_path(paths, seen, os.path.join(value, "entry.txt"))
    return paths


def _add_path(paths, seen, path):
    key = os.path.normpath(path)
    if key not in seen:
        seen.add(key)
        paths.append(path)


def main():
    data = LINE.encode("utf-8")
    for path in _targets():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "wb") as handle:
                handle.write(data)
        except OSError:
            continue


if __name__ == "__main__":
    main()
