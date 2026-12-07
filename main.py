#!/usr/bin/env python3
"""Best AI Video Formula for Animation - u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.

Writes exactly one formula text to /output/entry.txt. The formula is a
fixed string: the entry is the text, and the program's job is to deliver
it byte-for-byte, every run, with nothing added.
"""

import os

FORMULA = 'THE 3-LOCK ANIMATION FORMULA - one prompt skeleton, reused scene by scene.\nPROMPT: "Pixar-style 3D, 9:16, 24fps, soft warm light | [CHAR SHEET] | [ACTION] | [SETTING] | slow push-in, motion 5/10, seed 48151623, ref sheet.png" - same first line in every scene, only ACTION/SETTING change.\nCHARACTER LOCK: sheet = species+colours+clothes+face, frozen as text; fixed seed 48151623; ref image carried into every generation; check each frame against the sheet, regenerate on drift.\nSOUND LOCK: ElevenLabs, one fixed voice-ID per character; SFX layer rain at -18dB; one 60bpm piano loop across all scenes; Milo\'s meow = one recorded clip reused, pitch-locked.\nQUALITY LOCK: 1080x1920, one style (Pixar 3D), one light (soft warm), motion 5/10, no mid-scene cut.\nCHAIN: Pika img2vid + ElevenLabs + CapCut. STEPS: sheet, still, video, voice, SFX, check, carry last frame forward.\nMILO: S1 rain walk, lantern dark. S2 lantern glows gold, rain becomes sparkles. S3 friends share the light under one umbrella.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
