"""Write the competition entry: one programmer joke, one line, <= 140 chars."""

import os
from pathlib import Path

ENTRY = "I asked the AI to fix my bug; now I have two bugs and a confident explanation of why both are features."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def output_path() -> Path:
    return Path(OUTPUT_DIR) / "entry.txt"


def validate(entry: str) -> None:
    """Enforce the competition gate: 1-140 chars, one non-blank line."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-blank with no leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-140")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    expected = (ENTRY + "\n").encode("utf-8")
    path.write_bytes(expected)
    # Verify byte-exactly: fail loudly instead of shipping a bad entry.
    actual = path.read_bytes()
    if actual != expected:
        raise RuntimeError(f"verification failed: wrote {len(expected)} bytes, read back {len(actual)}")
    # The file on disk must itself pass the gate (one line, 1-140 chars).
    validate(actual.decode("utf-8").rstrip("\n"))
    print(f"Wrote {path} ({len(ENTRY)} chars, {len(expected)} bytes)")


if __name__ == "__main__":
    main()
