#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send.

Writes the single entry line to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), exactly as the grader expects.
"""

import os

LINE = (
    "My out-of-office said two weeks of leave. "
    "Your fourteen messages say you read it as a challenge."
)


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    # The whole entry is one breath long; keep the file just as plain.
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
