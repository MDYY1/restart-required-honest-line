#!/usr/bin/env python3
"""Restart Required to Update: writes /output/entry.txt."""
from pathlib import Path

LINE = "Restart required to install updates. Later is available for 4 hours; the restart is scheduled for minute 3 of your upload."


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()