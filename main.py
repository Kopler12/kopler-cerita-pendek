#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — make.fun bounty entry.

Writes one original short story, "Bayu dan bayangannya", to
/output/entry.txt, as the competition gate requires.

The story: Bayu races his own shadow down a narrow alley — until one
evening the shadow stops, turns, and runs the other way, leading him
through a closed market and over a rusty bridge to the seashore, where
it stands on the water and points at a small departing ship. On that
ship his father — until now only a faded photograph on the wall — is
waving. The shadow was never fleeing him; it was showing him the way
home.

Gate (from the competition brief): /output/entry.txt must be UTF-8
text of 1 to 1000 characters, not only white space. The story below is
789 characters, deterministic, and needs no network and no input.

Every beat is a single paintable frame — the alley race, the shadow
standing on the water, the waving father on the ship — so the text can
be storyboarded scene by scene for AI animation.
"""

import os

ENTRY = (
    "Bayu berlomba dengan bayangannya sendiri di trotoar gang sempit "
    "— siapa yang sampai ke ujung duluan. Suatu senja, bayangannya "
    "berhenti, menoleh, lalu berlari sendiri ke arah sebaliknya, "
    "masuk ke rumah-rumah, ke gang-gang yang tak pernah Bayu datangi. "
    "Bayu mengejarnya semalaman: melewati pasar yang tutup, jembatan "
    "berkarat, sampai ke tepi laut, tempat bayangannya berdiri di "
    "atas air, menunjuk ke arah kapal kecil yang berlayar menjauh. "
    "Di kapal itu, ayahnya melambaikan tangan — ayah yang selama ini "
    "hanya ada di foto kusam di dinding. Bayu mengerti: bayangannya "
    "bukan lari darinya, melainkan menunjukkan jalan pulang. Sejak "
    "malam itu, setiap kali senja tiba, Bayu dan bayangannya berjalan "
    "berdampingan, tidak lagi berlomba, menuju rumah — karena "
    "seseorang yang ditunggu akhirnya pulang."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate limits from the competition brief.
MIN_LENGTH = 1
MAX_LENGTH = 1000


def validate_entry(text: str) -> None:
    """Raise a clear error if the entry breaks any gate rule."""
    if not isinstance(text, str):
        raise TypeError(f"entry must be str, got {type(text).__name__}")
    if not text.strip():
        raise ValueError("entry must not be blank or only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(text)} outside allowed "
            f"{MIN_LENGTH}-{MAX_LENGTH} characters"
        )
    # Must survive a strict UTF-8 round trip exactly as written.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not clean UTF-8 text")


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated entry, then verify the bytes on disk."""
    validate_entry(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "rb") as f:
        raw = f.read()
    if raw != text.encode("utf-8"):
        raise ValueError("written entry differs from the intended bytes")


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
