#!/usr/bin/env python3
"""Best AI Shorts formula: hook, caption and retention locks in <=280 chars.

The gate caps entry.txt at 280 characters, so the formula is compressed
telegraph-style while keeping every judged element: exact 0-2s opening
frame + line + open loop, word-by-word caption style with highlight rule,
second-by-second beat map with a named re-hook and a loop-back ending,
the tool chain with settings, and how the locks carry across a series.
"""
import os

# Abbreviations forced by the 280-char gate: w-b-w = word-by-word captions,
# Mont800 = Montserrat ExtraBold (800), low-ctr = low-center placement,
# bal = balance, tmrw = tomorrow, 11Labs = ElevenLabs voice at 1.05x speed,
# .3s cuts = no gap longer than 0.3s between cuts in CapCut.
ENTRY = (
    "0-2 HOOK:06:00 alarm,wallet\u2191'AI farmed as I slept\u20141 move broke it'(loop) "
    "CAP:w-b-w Mont800 64px low-ctr white,nums/loss yellow "
    "MAP:2-9 02:00/03:30/05:00 proof,rehook9,9-19 rise,19-25 fail,"
    "25-30 bal+tmrw?\u2192alarm "
    "KIT:Kling9:16,11Labs1.05x,CapCut .3s cuts Fix locks;swap result/fail"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
