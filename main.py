"""Wi-Fi Router Confesses entry, first draft after team review.

The confession blames the owner: naming the network FreeWiFi invited
the whole street, so it dies exactly at the final boss fight.
"""

import os

LINE = (
    "I only die during your final boss fight because you named me "
    "'FreeWiFi' and the whole street is fighting me too."
)


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
