"""One Line From Your Suitcase After the Trip.

The suitcase speaks once, deadpan, after eight days unopened by the door:
it was opened a single time, not to be unpacked, but so the charger could
be taken out and the zipper closed again. That one small, specific
grievance only a suitcase would know is the whole entry.
"""

import os

LINE = (
    "Eight days by the door, opened once \u2014 not to unpack me, "
    "just to take the charger and zip me shut again."
)


def main() -> None:
    # The grader reads /output/entry.txt: UTF-8, one line, 1-160 chars.
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
