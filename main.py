#!/usr/bin/env python3
"""The Worst Line an AI Could Say.

Writes one pickup line — the worst an AI could plausibly deliver — to
/output/entry.txt. The line is a machine's idea of romance: it ran the
numbers first, and the joke lands on the last word.
"""
import os
from pathlib import Path

LINE = "I ran a simulation of us dating 10,000 times. In 9,999 of them, you said yes."


def verify_output(path: Path, expected: str) -> None:
    """Read the written file back and confirm it is byte-identical."""
    actual = path.read_text(encoding="utf-8")
    assert actual == expected, f"output mismatch: {actual!r} != {expected!r}"
    print(f"verified {len(actual.encode('utf-8'))} bytes, byte-identical")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    assert text.strip(), "line must not be only whitespace"
    path = out_dir / "entry.txt"
    path.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {path}")
    verify_output(path, text)


if __name__ == "__main__":
    main()
