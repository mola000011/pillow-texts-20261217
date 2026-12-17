"""Your Pillow Texts You at Midnight — writes the one-liner to /output/entry.txt."""

import os

TEXT = "After a thousand nights of listening, I'm out of advice — sleep, or don't. I'm too tired to care."
# Angle: the pillow as an exhausted therapist who has given up advising.
# One line, ends with a period, no trailing newline, UTF-8 bytes (em dash U+2014 kept verbatim).

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(TEXT.encode("utf-8"))

if __name__ == "__main__":
    main()
