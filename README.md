# Best AI Video Formula for Animation

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/0xsolsepatu/video-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/0xsolsepatu/video-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A one-page, repeatable formula for AI animation video that locks character, sound and quality scene by scene, so every clip in a series looks and sounds like it came from the same production. Entered in [make.fun's "Best AI Video Formula for Animation — Lock Character, Sound & Quality" bounty](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) ($2 prize, deadline 2026-12-07T16:30:00Z).

## Run it

```sh
python3 main.py
```

## What it is

`main.py` writes one fixed formula text (997 characters, pure ASCII) to
`/output/entry.txt`. The formula — "THE 3-LOCK ANIMATION FORMULA" — is a
repeatable recipe for AI animation video: one prompt skeleton reused scene by
scene, with a character lock (character sheet + fixed seed 48151623 + reference
image carried into every scene), a sound lock (one fixed ElevenLabs voice per
character, rain SFX at -18dB, one 60bpm piano loop, Milo's meow as one reused
clip), and a quality lock (1080x1920, 9:16, 24fps, Pixar-style 3D, soft warm
light, motion 5/10, slow push-in, no mid-scene cut). Tool chain: Pika (img2vid)
+ ElevenLabs + CapCut. The formula is applied scene by scene to the example
story "Milo the Orange Cat and the Rain Lantern" (S1 rain walk, S2 lantern
glows gold, S3 friends share the light under one umbrella), and each scene
starts from the previous scene's last frame so consistency carries forward.

## How it was chosen

Three candidate formulas (A, B, C) were drafted from scratch and mock-judged
head-to-head with Gemini (gemini-3.5-flash-lite) using the competition's
published judging criteria, in both label orders where the API allowed.
Candidate B won: vs A by margins 2 and 4 (both orders), vs C by margin 3;
the single reverse call (C vs B, margin 4) rested on a false premise — it
claimed B has no per-scene prompts, when B plainly lists Milo S1/S2/S3 — and
was discounted as a Gemini misread. Two calls failed (one 429, one 503) and
were retried once; the 503 never cleared. Full mock-judge record is in the
build session notes.

## Determinism

`main.py` writes a fixed string, so every run is byte-identical. Verified by
running it twice and comparing sha256 hashes (see build notes).

## Layout

- `main.py` — entrypoint; writes the formula to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
