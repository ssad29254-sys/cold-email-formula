#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send entry.

Formula first, then a sendable example: audience (hiring managers),
pain (candidates ghost after round two), quantified proof (replies +31%),
and a tiny call to action (want the 3-line script?).
Prints the line and writes /output/entry.txt, the file the scorer reads.
"""
import os
LINE = "[Pain in their words] → [one proof] → [tiny CTA]. 'Hiring managers: candidates ghost after round two—we lifted replies 31% for a 40-person firm. Want the 3-line script?'"
def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
if __name__ == "__main__":
    main()
