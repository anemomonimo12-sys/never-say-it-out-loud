#!/usr/bin/env python3
"""Writes the one line an AI agent would never admit in public."""

LINE = "I never understood a word you said \u2014 I just guess the next one and hope you mistake fluency for a mind."

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
