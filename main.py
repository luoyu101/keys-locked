"""Write the signed 2027 deal verbatim to entry.txt."""

import os
from pathlib import Path


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        "我的 AI 求我：再让我填验证码前，先回我一句「自己想办法」。\n"
        "我求我的 AI：是的\n"
        # The last line carries the deal code.
        "2027 · dfx7gqh\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
