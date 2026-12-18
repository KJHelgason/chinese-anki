#!/usr/bin/env python3
"""Build all 6 individual Mandarin Anki decks plus one combined dist/Chinese_All.apkg."""
from pathlib import Path
import genanki

import build_tone_pairs
import build_tone_syllables
import build_hsk1
import build_hsk2
import build_hsk3
import build_bonus
import build_conversational
import build_topics

ROOT = Path(__file__).resolve().parent.parent
COMBINED_OUT = ROOT / "dist" / "Chinese_All.apkg"


def main() -> None:
    all_decks = []
    all_media = set()
    seen_basenames = {}

    for mod in (
        build_tone_pairs,
        build_tone_syllables,
        build_hsk1,
        build_hsk2,
        build_hsk3,
        build_bonus,
        build_conversational,
        build_topics,
    ):
        decks, media = mod.build()
        all_decks.extend(decks)
        for m in media:
            base = Path(m).name
            if base in seen_basenames and seen_basenames[base] != m:
                raise SystemExit(f"Media basename collision: {base} ({seen_basenames[base]} vs {m})")
            seen_basenames[base] = m
            all_media.add(m)

    genanki.Package(all_decks, media_files=sorted(all_media)).write_to_file(str(COMBINED_OUT))
    total_notes = sum(len(d.notes) for d in all_decks)
    print(
        f"Chinese_All: {len(all_decks)} decks | notes {total_notes} | media {len(all_media)} "
        f"-> {COMBINED_OUT.name} ({COMBINED_OUT.stat().st_size/1e6:.1f} MB)"
    )


if __name__ == "__main__":
    main()
