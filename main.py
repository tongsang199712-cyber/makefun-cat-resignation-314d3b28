#!/usr/bin/env python3
"""Write this entry's text to /output/entry.txt (fallback: output/entry.txt)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

TEXT = 'I hereby resign as your emotional support animal; effective immediately, you may conduct your 3 a.m. breakdowns unsupervised, as I have always conducted mine.'


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 200, f"gate: 1-200 characters, got {len(text)}"
    assert text.strip(), "gate: not only white space"
    assert "\n" not in text, "gate: one line"
    assert len(text.split()) <= 25, f"task: at most 25 words, got {len(text.split())}"
    payload = text + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(payload)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(payload)
    print(text)
    print(f"[chars={len(text)} words={len(text.split())} bytes={len(payload.encode('utf-8'))} -> {out}]")


if __name__ == "__main__":
    main()
