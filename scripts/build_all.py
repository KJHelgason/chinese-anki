#!/usr/bin/env python3
"""Build all 5 Mandarin Anki decks into dist/."""
import build_tone_pairs
import build_tone_syllables
import build_hsk1
import build_hsk2
import build_conversational


def main() -> None:
    build_tone_pairs.build()
    build_tone_syllables.build()
    build_hsk1.build()
    build_hsk2.build()
    build_conversational.build()


if __name__ == "__main__":
    main()
