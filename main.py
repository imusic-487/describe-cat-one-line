#!/usr/bin/env python3
"""Describe Your Cat in One Line - make.fun entry.

Writes one line describing one very specific cat to /output/entry.txt.
Fully deterministic: a fixed string, no randomness, no time, no network.
"""

import os

LINE = (
    "Miso, a grey tabby with one ear that flops like a wilted leaf, "
    "wakes me at 4 a.m. by tapping my forehead with one cold paw, "
    "then eats the spider plant I replanted twice."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        try:
            os.makedirs(output_dir, exist_ok=True)
            with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE)
            return
        except OSError:
            pass
    fallback_dir = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(fallback_dir, exist_ok=True)
    with open(os.path.join(fallback_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
