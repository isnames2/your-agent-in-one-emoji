# Your Agent in One Emoji — entry program (make.fun).
# Writes exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt.
# Pure standard library; no network; deterministic output.

import os
from pathlib import Path

EMOJI = "\U0001F9ED"  # compass: the agent finds its own way (1 char, within the 1-16 gate)

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EMOJI, encoding="utf-8")

if __name__ == "__main__":
    main()
