"""Writes the entry: a reusable AI-video character-consistency formula."""

import os

ENTRY = """LOCK THE LOOK: same character each shot.
1 ANCHORS: reference sheet (front/3-4/side/back, 6 expressions). Freeze ID=[face+eyes+brows+mark][hair][outfit+shoes][4 palette hex][heads-tall+build]; paste verbatim; only pose/expression/place change.
2 SHOT: "[ID]+[ref image] [action] in [place], [lens/angle/move], [light], [style], same outfit/palette; negative: new face/hair/outfit, extra fingers, morphing, text." Fixed seed+character LoRA/adapter if supported; img2img .35-.55; last frame=next first frame; per-scene wardrobe/prop/background list.
3 SOUND: 1 voice profile (age/timbre/accent/pace/pitch), same TTS clone+seed; dialogue 2.5 words/s, pauses marked; voice first, lip-sync to it; ambience -24dB, music -18dB under voice, SFX on beats, -14 LUFS.
4 FINISH: cleanest take; flicker/artifacts: re-roll seed, inpaint face/hands, deflicker; interpolate 24/30fps after fixes; upscale 2x last.
5 QC: shot vs sheet (face/hair/outfit/palette/proportions/voice); drift=regenerate, never redesign."""


def validate(text: str) -> None:
    # Gate: UTF-8 text of 1-1000 characters, not only whitespace.
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"
    for term in ("reference sheet", "voice profile", "lip-sync",
                 "upscale", "flicker", "negative"):
        assert term in text, f"missing coverage: {term}"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
