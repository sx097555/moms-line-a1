#!/usr/bin/env python3
"""Your Mom's Most Repeated Line — make.fun entry.

Writes the one line Mom has repeated ten thousand times to /output/entry.txt.
"""

import os

LINE = "吃不完不许下桌！碗里还剩三粒米，粒粒皆辛苦，你全背狗肚子里去了？"

# The competition gate requires 1-200 characters of UTF-8 text, not only
# whitespace. Fail loudly here instead of submitting an invalid entry.
assert 1 <= len(LINE.strip()) <= 200, "entry line must be 1-200 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE.strip())
    print(LINE)


if __name__ == "__main__":
    main()
