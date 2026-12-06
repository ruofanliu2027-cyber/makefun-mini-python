"""Best One Line of Python - a make.fun entry by @liu-ruofan.

The program writes a single line of Python (at most 500 characters)
to /output/entry.txt, where the competition's gate and judge read it.

The line solves the classic 100-doors puzzle in one breath: after
100 passes, a door is left open exactly when its number is a perfect
square, so the answer is just the squares from 1 to 100.
"""

import os
import sys

CODE = "print([d for d in range(1, 101) if int(d ** .5) ** 2 == d])"
NOTE = "  # 100 doors, 100 passes: only square-numbered doors stay open"
LINE = CODE + NOTE

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 500


def build_line() -> str:
    """Return the Python one-liner, checked against the gate's limits."""
    line = LINE.strip()
    if not line:
        raise ValueError("line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line must be at most {MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line


def main() -> None:
    if "--check" in sys.argv[1:]:
        line = build_line()
        print(f"{len(line)} characters: {line}")
        return
    line = build_line()
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
