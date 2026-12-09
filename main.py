"""Writes one sentence that could only come from a person."""

import os


def build_proof():
    tab_count = 214
    mistypes = 2
    parts = [
        f"I have {tab_count} unread tabs",
        "a knee that predicts rain badly",
        f"and I still typed my own password wrong {mistypes} times this morning",
    ]
    # A plain join keeps the sentence in one breath, as the brief asks;
    # the final clause carries the proof, so it stays unadorned.
    sentence = ", ".join(parts[:-1]) + ", " + parts[-1] + "."
    sentence = sentence.replace("  ", " ")
    return sentence


def main():
    text = build_proof()
    words = text.split()
    assert 1 <= len(words) <= 25, len(words)
    assert 1 <= len(text) <= 250, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
