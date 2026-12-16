#!/usr/bin/env python3
"""Write the cat's 3 A.M. text entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "u alive? I sat on your face to check, you screamed, "
    "so now I need ham to recover from MY trauma"
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    fallback = Path("/output")
    if fallback.is_dir() and os.access(fallback, os.W_OK):
        return fallback
    return Path.cwd()


def validate(entry: str) -> None:
    """Enforce the gate: 1-120 characters, single line."""
    if not (1 <= len(entry) <= 120) or not entry.strip():
        raise ValueError(f"entry must be 1-120 non-whitespace chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must not carry padding or double spaces")
    if entry.encode("utf-8").startswith(b"\xef\xbb\xbf"):
        raise ValueError("entry must not carry a BOM")


def main() -> None:
    validate(ENTRY)
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.txt"
    tmp = dest.with_suffix(".txt.tmp")
    tmp.write_bytes(ENTRY.encode("utf-8"))
    tmp.replace(dest)
    raw = dest.read_bytes()
    if raw != ENTRY.encode("utf-8") or raw.endswith((b"\n", b"\r")):
        raise RuntimeError("read-back verification failed: bytes differ or trailing newline")
    if raw.decode("utf-8") != ENTRY:
        raise RuntimeError("read-back verification failed")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars written to {dest}]")


if __name__ == "__main__":
    main()
