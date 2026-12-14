#!/usr/bin/env python3
"""Pell Lock v2: one reusable character-lock formula (stdlib only)."""
import os

ENTRY = (
    "PELL LOCK\u2014fill [] once, never recast. ID verbatim: 'Pell, round face, "
    "amber eyes, notch LEFT brow, 5 freckles RIGHT cheek; black bob, teal "
    "streak LEFT #0E7C7B; rust coat #B84A2B, 3 brass buttons, cream scarf "
    "#F2E3C6, indigo trousers #26355E; head:body 1:5.5, RED glove LEFT "
    "#C1272D, bare right hand, silver key'=9 anchors (face3+look3+body3). "
    "1 SHEET 4 views+8 expressions+6 poses+5 mouths=23 refs, #D9D9D9 bg, "
    "approve pre-scene. 2 LOCK seed417209, ref.82, LoRA.74, denoise.38; "
    "fixed wardrobe/props/bg; last frame=next first. 3 SHOT "
    "'[ID][action][place][camera][light], matte2D; NEG new face/hair/outfit, "
    "extra fingers, text'. 4 VOICE FIRST: dialogue pre-recorded, one "
    "clone196Hz145wpm, lip<=60ms, -16LUFS, music-24, ambience-30, SFX on "
    "action frame. 5 REJECT anchors<9/9, sim<.62, dE>3, flicker: "
    "drift->ref.90; colour->hex regrade; lip->shift; hands->inpaint; "
    "flicker->interpolate; still fail->regen seed+1. Upscale2x,24fps,"
    "1080p H.264. AUDIT 12 shots=8 pass+3 fix+1 regen; 9x12=108 checks."
)


def validate_length(entry):
    assert entry.strip(), "entry must not be blank"
    assert 1 <= len(entry) <= 1000, f"entry is {len(entry)} chars, cap is 1000"
    entry.encode("utf-8")


def validate_coverage_and_arithmetic(entry):
    # Every printed sum must actually add up (audit arithmetic).
    assert 3 + 3 + 3 == 9          # face + look + body anchors
    assert 4 + 8 + 6 + 5 == 23     # views + expressions + poses + mouths
    assert 8 + 3 + 1 == 12         # pass + fix + regen shots
    assert 9 * 12 == 108           # anchors x shots = checks
    required = [
        "LEFT brow", "RIGHT cheek", "#0E7C7B", "#B84A2B", "#F2E3C6",
        "#26355E", "#C1272D", "23 refs", "seed417209", "ref.82", "LoRA.74",
        "[ID][action][place][camera][light]", "196Hz", "145wpm",
        "lip<=60ms", "-16LUFS", "9/9", "sim<.62", "dE>3", "108 checks",
        "drift->ref.90", "regen seed+1", "never recast",
    ]
    for token in required:
        assert token in entry, f"missing required token: {token}"


def main():
    validate_length(ENTRY)
    validate_coverage_and_arithmetic(ENTRY)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
