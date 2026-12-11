#!/usr/bin/env python3
"""One-line 3-ingredient recipe entry for make.fun.

Writes exactly one line to entry.txt under MAKEFUN_OUTPUT_DIR
(falling back to /output), as the gate requires.
"""
import hashlib
import os
import sys
from pathlib import Path

ENTRY = (
    "Char thick cabbage wedges 8 min/side in a dry cast-iron till "
    "black-edged, melt in butter, shower with parmesan: smoky, "
    "silky, steakhouse-sweet."
)


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def verify() -> int:
    """Re-derive the entry and check it against the gate.

    Gate: UTF-8 text, 1-160 characters, not only whitespace, one line.
    Also compares the sha256 of the written file (if present) with the
    sha256 of the entry this program derives.
    """
    raw = ENTRY.encode("utf-8")
    text = raw.decode("utf-8")  # raises if not valid UTF-8
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 160, f"char count {len(text)} outside 1-160"
    assert text.strip(), "entry must not be only whitespace"
    digest = hashlib.sha256(raw).hexdigest()
    written = output_dir() / "entry.txt"
    if written.exists():
        on_disk = written.read_bytes()
        assert hashlib.sha256(on_disk).hexdigest() == digest, "sha256 mismatch"
        assert on_disk == raw, "written entry differs from derived entry"
    print(f"verify OK: {len(text)} chars, sha256 {digest}")
    return 0


def main() -> None:
    if "--verify" in sys.argv[1:]:
        raise SystemExit(verify())
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
