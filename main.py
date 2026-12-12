"""Funniest Error Message for Real Life — writes to /output/entry.txt."""
import os

TEXT = (
    "Error 0x2F: sock not found — the laundry confirmed receipt of two "
    "socks and returned one, as is tradition; retrying will not help."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 180, "entry must fit the 180-character gate"
    assert len(TEXT.split()) <= 25, "entry must stay within 25 words"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    else:
        print(TEXT)


if __name__ == "__main__":
    main()
