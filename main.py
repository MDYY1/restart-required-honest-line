"""Restart Required to Update: writes the line to /output/entry.txt."""
import pathlib

TEXT = "Restart required to install updates. Later is available for 4 hours; the restart is scheduled for minute 3 of your upload."


def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


write_entry()