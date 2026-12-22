#!/usr/bin/env python3
"""Write the fridge's dating profile line (gate: <=280 chars, one line)."""
import os
from pathlib import Path

LINE = (
    "He is single, emotionally available at 2 a.m., owns three mustards, "
    "one heroic egg, and a mystery tub even I am afraid to open - swipe "
    "right if you bring groceries."
)

def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output")
    return Path("./output")

def validate(line: str) -> str:
    assert "\n" not in line and 1 <= len(line) <= 280 and line.strip()
    return line

def main() -> None:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
