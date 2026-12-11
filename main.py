#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — make.fun entry.

Prints exactly one line: the Moon reviewing Earth after watching it
for four billion years. No input, no network, no secrets, no
randomness — deterministic.

The grader compares /output/entry.txt, so main() also writes that
file: to MAKEFUN_OUTPUT_DIR when it is set (local runs), otherwise
to /output (the grading sandbox).

The line is 129 characters: the setup is the Moon's four-billion-year
service (pulling the tides), the sting is the thanklessness of it
(a flag, footprints), and the last words are where it lands — the
species that looks up and calls it love, while the Moon got nothing.
"""

LINE = (
    "Four billion years pulling your tides, and all I got was a flag, "
    "footprints, and a species that looks up at me and calls it love."
)


def main() -> None:
    # Guard the entry contract: exactly one line, at most 140 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140
    print(LINE)
    # Write the line where the grader looks for it.
    import os
    from pathlib import Path

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    # Read it back: the graded artifact must be exactly the line above.
    assert entry_path.read_text(encoding="utf-8") == LINE + "\n"


if __name__ == "__main__":
    main()
