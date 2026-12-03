#!/usr/bin/env python3
"""One Emoji for Your Wallet Today.

Writes exactly one emoji -- the melting face -- to /output/entry.txt.
The wallet is not empty, not gone, not frozen: it is melting, right now,
in real time, and there is nothing to do but watch it drip.
"""

import os

EMOJI = "\U0001fae0"  # 🫠 MELTING FACE


def main() -> None:
    if len(EMOJI) != 1:
        raise ValueError("entry must be exactly one emoji")
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    tmp_path = output_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EMOJI)
    os.replace(tmp_path, output_path)


if __name__ == "__main__":
    main()
