"""Write one line of advice for someone starting over.

The program is deterministic: it always writes the same single
sentence to /output/entry.txt, creating the output directory first
so it also runs cleanly outside the sandbox.
"""

import os

LINE = (
    "Tonight, tape a kind note to the mirror for morning-you: "
    "be the friend your first day needs."
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"line is {len(LINE)} characters, gate is 1-120")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
