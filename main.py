"""One-line excuse for replying 'k' to a three-paragraph message.

Writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, deterministic: the same bytes every run.
"""

import os
from pathlib import Path

EXCUSE = (
    "My phone overheated halfway through paragraph two, "
    "so it answered 'k' on my behalf and filed for workers' comp."
)


def check_gate(text: str) -> None:
    """Enforce the gate before writing: 1-140 chars, one line, not blank."""
    if not text.strip():
        raise ValueError("excuse is blank")
    if "\n" in text:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"excuse is {len(text)} chars, gate is 1-140")


def main() -> None:
    check_gate(EXCUSE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
