#!/usr/bin/env python3
"""Entry: Your Pillow Texts You at Midnight.

Writes the final one-line text to /output/entry.txt as UTF-8 bytes.
The text is 97 characters / 99 bytes UTF-8 (the em dash U+2014 is 3 bytes).
"""

import os

# Angle: the pillow finally talks back after a thousand silent nights —
# too tired to care whether you sleep or not. Deadpan, one line, ends
# with a full stop. Byte note: the em dash (U+2014) is 3 bytes in UTF-8,
# so the text is 97 characters but 99 bytes; the output must be exactly
# those bytes, with no trailing newline appended.

TEXT = "After a thousand nights of listening, I'm out of advice \u2014 sleep, or don't. I'm too tired to care."

OUTPUT = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "wb") as f:
        f.write(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
