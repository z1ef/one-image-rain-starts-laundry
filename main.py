"""One Image: Rain Starts the Second the Laundry Goes Out.

Writes the entry image (entry.png, shipped in this repository) to
/output/entry.png, byte for byte, on every run. No network, no input.
"""

import os


def main() -> None:
    # The image ships beside this file; the grader runs /bot/main.py,
    # so resolve it from __file__, never from the working directory.
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.png"), "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
