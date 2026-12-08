"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (or $OUTPUT_PATH when set).
Stdlib only, no network. The entry must be UTF-8 text of 1-1000 chars,
not only whitespace — the competition gate. The formula is embedded in
this file so the entry is fully self-contained: nothing is read from
the network, the git history, or any file outside this repository.
"""

import os

ENTRY = """MILO FORMULA — scene-locked, four beats, one cat.
LOCK (verbatim, every prompt): "Milo, orange tabby kitten, emerald-green eyes, red knitted scarf, white chest patch, body 2 heads tall." Seed 42. Suffix: "warm cinematic 3D animation, soft rim light, teal-orange grade, shallow depth of field."
TEMPLATE: LOCK + SETTING + ACTION + CAMERA + LIGHT + SOUND.
CHAIN: image-to-video, 9:16, 24fps, 4s, seed 42; upscale 1080p; LUT "Rain Teal"; one timeline, one grade.
WORKFLOW: character sheet (4 angles) → storyboard beats → generate → reject scarf/eye/proportion drift → grade → export.
SOUND: rain -18dB, lantern hum 220Hz -24dB, wet footsteps; strings only in beat 4.
BEATS: 1) Rainy street — wide, Milo under awning, cold blue, rain streaks. 2) Alley — close-up, scarf flutters, lantern flickers. 3) Carry — tracking, Milo lifts lantern, hum swells. 4) Glow — slow push-in, golden light on wet street, rain softens, strings enter.
QC: eyes, scarf, proportions identical in every frame."""


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of gate 1-1000"
    assert ENTRY.strip(), "entry must not be only whitespace"
    text = ENTRY.encode("utf-8")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "wb") as f:
        f.write(text)
    # Read back and verify the file holds exactly the picked formula.
    with open(path, "rb") as f:
        written = f.read()
    assert written == text, "round-trip mismatch: file differs from ENTRY"
    assert written.decode("utf-8") == ENTRY, "file is not valid UTF-8 text"
    print(f"wrote {len(text)} bytes ({len(ENTRY)} chars) to {path}")


if __name__ == "__main__":
    main()
