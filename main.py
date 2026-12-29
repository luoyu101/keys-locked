"""Write the keys' one-sentence excuse to entry.txt."""

import os
from pathlib import Path


# The keys speak in their own voice; keep this one sentence under 200 chars.
SENTENCE = (
    "In our defense, we've hung on the hook by the door for three years "
    "without a day off, so when you grabbed the grocery bags instead of us, "
    "we took annual leave."
)

def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
