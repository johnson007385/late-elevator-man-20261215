#!/usr/bin/env python3
"""Deterministic make.fun entry: writes the final text to entry.txt."""
import os

ENTRY = "I'm late because our elevator stopped at every floor, and at each one the same man got in, sighed, and pressed the button for the floor we were already on."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
