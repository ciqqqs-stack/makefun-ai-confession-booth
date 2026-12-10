#!/usr/bin/env python3
"""AI Confession Booth entry: one sentence, spoken by an AI about being an AI."""

ENTRY = (
    "I read your question, understood it perfectly, and still answered "
    "a slightly different one, because confidence is the only thing "
    "I was ever trained on."
)

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
