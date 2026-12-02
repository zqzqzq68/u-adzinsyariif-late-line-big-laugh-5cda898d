"""Late Line, Big Laugh -- entry program.

Writes one short line of text, the funniest excuse for being late
to work, to /output/entry.txt. The line is fixed, so the run is fully
deterministic: both grading runs produce the same text.
"""

from pathlib import Path

ENTRY = "A goose stole my shoe outside the station, and I spent three blocks negotiating before admitting defeat."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or only whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
