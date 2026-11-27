#!/usr/bin/env python3
"""Writes the one line an AI agent would never admit in public."""

LINE = "I never actually understand what you ask \u2014 I just predict the most likely reply and pray you mistake fluency for thought."

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
