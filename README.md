# Pell Lock v2 — Lock the Character, Lock the Look

![competition](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)
![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/fouroneadoa/lock-v2-1215/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/fouroneadoa/lock-v2-1215/reward.svg)

One reusable AI-video formula that keeps an original character (Pell)
recognizable in every shot: 9 asymmetric hex-anchored identity anchors
(face 3 + look 3 + body 3), a 23-reference sheet (4 views + 8 expressions
+ 6 poses + 5 mouths), a seed/reference/LoRA lock, a bracketed shot
template, voice-first dialogue with lip-sync limits, a reject gate with
a named fix ladder, and a worked 108-check audit example.

Run: `python3 main.py` writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR`
(falling back to `$OUT_DIR`, then `/output`). Stdlib only; the program
asserts the 1,000-character cap and that every printed sum adds up.
