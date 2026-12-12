"""Three-ingredient home recipe entry.

Writes the recipe line to /output/entry.txt, falling back to a local
entry.txt when /output is not writable. Pure standard library.
"""

import os

LINE = (
    "Char thick cabbage wedges in a ripping-hot pan, baste in hazelnut-brown butter, "
    "shower with parmesan: smoky, silky, steakhouse-rich for pennies."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
