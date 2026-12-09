#!/usr/bin/env python3
"""Write a one-line Friday 5 PM hotfix commit message to entry.txt.

Deterministic, no network, reads nothing outside the repo. The output
directory comes from MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os


MESSAGE = "Revert Friday 4:58 deploy: signup charged cards, created zero accounts."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, exist_ok=True)
    # A freshly created output folder must be mode 0755 from the moment
    # it is created. Never chmod /output itself when it already exists.
    if created:
        os.chmod(output_dir, 0o755)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(MESSAGE)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
