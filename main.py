"""Write the one-sentence entry to entry.txt in the output directory.

The output directory is read from MAKEFUN_OUTPUT_DIR and defaults to
/output when that variable is unset or empty.
"""

import os
from pathlib import Path


ENTRY = (
    "Sorry, I paused to fact-check one tiny detail so I wouldn't sound "
    "wrong and resurfaced reading about Victorian mourning jewelry."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
