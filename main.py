"""make.fun entry: The Microwave's Best Excuse.

Writes the one-line excuse to entry.txt.
"""

import os
from pathlib import Path

# One line: the microwave's excuse for spinning but not heating.
# One line, 159 characters, within the 1-280 character limit.
LINE = "I spun for three minutes straight — the plate did laps, the light was on, the beep was confident. The heating element, however, has filed for early retirement."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
