#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint

The program writes the entry line to /output/entry.txt.
"""

import os


def main():
    # Use MAKEFUN_OUTPUT_DIR if set, otherwise default to /output
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_line = "I named my Wi-Fi password after my ex, so now every time they try to connect, they get rejected."
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(entry_line)
    print(entry_line)


if __name__ == "__main__":
    main()