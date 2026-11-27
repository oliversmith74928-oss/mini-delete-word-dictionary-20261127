"""Entry for make.fun bounty: The Word You'd Delete From the Dictionary.

Writes exactly one word to the output directory.
"""

import os


def main():
    # The word to erase: "synergy" -- the corporate buzzword whose
    # absence would make every meeting instantly better.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write("synergy\n")


if __name__ == "__main__":
    main()
