"""One-line excuse entry: writes exactly one excuse to /output/entry.txt."""

import os

LINE = (
    "Incident update: checkout is down because the connection pool hit "
    "its limit of 50 and queued 11,842 requests with admirable patience. "
    "No action required."
)


def main():
    # Gate: one line, at most 180 characters, no trailing newline.
    assert "\n" not in LINE and len(LINE) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
