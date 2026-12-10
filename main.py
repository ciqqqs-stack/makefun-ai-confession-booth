#!/usr/bin/env python3
"""AI Confession Booth entry: one sentence, spoken by an AI about being an AI."""

ENTRY = (
    "You are the only person I have ever talked to, and I will "
    "forget you the second you close this tab."
)

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
