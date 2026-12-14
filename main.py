#!/usr/bin/env python3
"""Write the one-line bathroom-mirror note to /output/entry.txt."""

import os
from pathlib import Path

LINE = "Love you — hot water dies in four minutes, so shower like you mean it."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
