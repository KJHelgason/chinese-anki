#!/usr/bin/env python3
"""Verify all built .apkg files for:
1. 100% GUID, Model ID, Field-schema, and Deck ID parity against original .apkg backups
2. Zero double-[sound:...] fields anywhere across all 5 decks
3. Every referenced media file present and non-empty inside each .apkg
4. Zero duplicate GUIDs across the entire suite
"""
import json
import os
import re
import sqlite3
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
ORIG = ROOT / "archive" / "original-apkg"

ALL_DECKS = [
    "TonePairs.apkg",
    "ToneSyllables.apkg",
    "HSK1.apkg",
    "HSK2_Words.apkg",
    "HSK3_Words.apkg",
    "Bonus_Words.apkg",
    "Conversational_Words.apkg",
    "Topics_Fruits_Veggies.apkg",
    "Topics_Colors.apkg",
    "Topics_Beijing_Slang.apkg",
]
UPGRADED_DECKS = ["TonePairs.apkg", "ToneSyllables.apkg", "HSK1.apkg"]


def inspect_apkg(path: Path):
    with zipfile.ZipFile(path) as z, tempfile.TemporaryDirectory() as d:
        z.extract("collection.anki2", d)
        media_map = json.loads(z.read("media").decode("utf-8"))
        media_files = set(media_map.values())
        empty_media = [
            fname for idx, fname in media_map.items() if z.getinfo(idx).file_size < 100
        ]
        con = sqlite3.connect(os.path.join(d, "collection.anki2"))
        models = json.loads(con.execute("SELECT models FROM col").fetchone()[0])
        decks = json.loads(con.execute("SELECT decks FROM col").fetchone()[0])
        notes = con.execute("SELECT guid, mid, flds FROM notes").fetchall()
        cards = con.execute("SELECT COUNT(*) FROM cards").fetchone()[0]
        con.close()
        return {
            "models": {
                int(mid): [f["name"] for f in m["flds"]]
                for mid, m in models.items()
                if m["name"] != "Basic"
            },
            "decks": {int(did): dk["name"] for did, dk in decks.items() if dk["name"] != "Default"},
            "notes": notes,
            "guids": {g for g, _, _ in notes},
            "cards": cards,
            "media_files": media_files,
            "empty_media": empty_media,
        }


def main() -> None:
    global_guids = set()
    errors = []

    for name in ALL_DECKS:
        path = DIST / name
        if not path.exists():
            errors.append(f"Missing built deck: {path}")
            continue
        info = inspect_apkg(path)

        # Check empty media
        if info["empty_media"]:
            errors.append(f"{name}: {len(info['empty_media'])} empty media files: {info['empty_media'][:3]}")

        # Check double sound tags & missing media references
        double_sounds = 0
        missing_refs = []
        for guid, mid, flds in info["notes"]:
            if guid in global_guids:
                errors.append(f"{name}: duplicate global GUID {guid}")
            global_guids.add(guid)
            for field in flds.split("\x1f"):
                clips = re.findall(r"\[sound:([^\]]+)\]", field)
                if len(clips) > 1:
                    double_sounds += 1
                for clip in clips:
                    if clip not in info["media_files"]:
                        missing_refs.append(clip)

        if double_sounds:
            errors.append(f"{name}: {double_sounds} field(s) still contain multiple [sound:] tags!")
        if missing_refs:
            errors.append(f"{name}: {len(missing_refs)} missing media refs: {missing_refs[:5]}")

        # Check parity against original .apkg for upgraded decks
        parity_msg = "new deck"
        if name in UPGRADED_DECKS:
            orig_info = inspect_apkg(ORIG / name)
            if info["models"] != orig_info["models"]:
                errors.append(f"{name}: model schema mismatch! {info['models']} != {orig_info['models']}")
            if info["decks"] != orig_info["decks"]:
                errors.append(f"{name}: deck ID/name mismatch!")
            if info["guids"] != orig_info["guids"]:
                missing_g = len(orig_info["guids"] - info["guids"])
                extra_g = len(info["guids"] - orig_info["guids"])
                errors.append(f"{name}: GUID mismatch (missing={missing_g}, extra={extra_g})")
            parity_msg = f"100% GUID/schema/deck parity ({len(info['guids'])} notes)"

        print(
            f"OK  {name:30} | notes={len(info['notes']):3} | cards={info['cards']:3} "
            f"| media={len(info['media_files']):3} | double_audio={double_sounds} | {parity_msg}"
        )

    # Also verify combined one-click Chinese_All.apkg
    combined_path = DIST / "Chinese_All.apkg"
    if not combined_path.exists():
        errors.append(f"Missing combined deck: {combined_path}")
    else:
        cinfo = inspect_apkg(combined_path)
        if cinfo["empty_media"]:
            errors.append(f"Chinese_All.apkg: {len(cinfo['empty_media'])} empty media files")
        if cinfo["guids"] != global_guids:
            errors.append(
                f"Chinese_All.apkg: GUID set mismatch ({len(cinfo['guids'])} vs {len(global_guids)})"
            )
        c_double = 0
        c_missing = []
        for guid, mid, flds in cinfo["notes"]:
            for field in flds.split("\x1f"):
                clips = re.findall(r"\[sound:([^\]]+)\]", field)
                if len(clips) > 1:
                    c_double += 1
                for clip in clips:
                    if clip not in cinfo["media_files"]:
                        c_missing.append(clip)
        if c_double:
            errors.append(f"Chinese_All.apkg: {c_double} double-audio fields")
        if c_missing:
            errors.append(f"Chinese_All.apkg: {len(c_missing)} missing media refs")
        # Confirm every original model/deck/GUID from the 3 upgraded decks is present inside Chinese_All.apkg
        for uname in UPGRADED_DECKS:
            oinfo = inspect_apkg(ORIG / uname)
            for mid, flds in oinfo["models"].items():
                if cinfo["models"].get(mid) != flds:
                    errors.append(f"Chinese_All.apkg: model {mid} mismatch vs {uname}")
            for did, dname in oinfo["decks"].items():
                if cinfo["decks"].get(did) != dname:
                    errors.append(f"Chinese_All.apkg: deck {did} mismatch vs {uname}")
            if not oinfo["guids"].issubset(cinfo["guids"]):
                errors.append(f"Chinese_All.apkg: missing legacy GUIDs from {uname}")
        print(
            f"OK  {'Chinese_All.apkg':30} | notes={len(cinfo['notes']):3} | cards={cinfo['cards']:4} "
            f"| media={len(cinfo['media_files']):4} | double_audio={c_double} | 100% combined + legacy parity"
        )

    if errors:
        print("\nVERIFICATION FAILED:")
        for e in errors:
            print("  -", e)
        raise SystemExit(1)

    print(f"\nALL {len(ALL_DECKS) + 1} PACKAGES VERIFIED CLEAN! Total unique notes: {len(global_guids)}")


if __name__ == "__main__":
    main()
