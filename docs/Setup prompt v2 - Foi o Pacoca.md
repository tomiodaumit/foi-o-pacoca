# Setup prompt v2: "Foi o Paçoca" (Nugget pipeline, corrected)

> Use this in any new chat to continue the series. It is the Nugget vs Humans setup prompt plus the fixes agreed on 2026-12-13/14. Episode format: "Formato do Episodio - Foi o Pacoca" (v3). Resources/IDs: "Handoff - recursos existentes". Current state: "handoff-pacoca".

## ⚠️ GREEN SCREEN RULE (user, repeated 2026-12-14): EVERYTHING ON GREEN
- **Every** Canva image for this series (reference sheets, heads, mouths, bodies, props, any character or object art) must be on a solid flat pure bright green **#00FF00** background, edge to edge. Never white, never transparent, never a room.
- Canva's generator usually ignores this and returns white/transparent even when the prompt says green. So: **every generation is immediately followed by the edit "Keep this image exactly as it is … only fill the whole background with solid flat #00FF00"**, and Claude checks the result is green BEFORE showing the user or asking them to download. The user must never be shown, or asked to download, a non-green sheet.
- No green on the characters themselves (a green t-shirt must be a clearly darker forest green). Never key off white.
- Sets/backgrounds are the only exception (they are full scenes, not keyed).

## 0. Series facts
- Main character: **Paçoca**, caramel Brazilian vira-lata (style A, Canva MAHdktNgf-M).
- Family (lineup v3, MAHdnvCcw6c): Vovó Dirce, Tio Jorge, Tia Neide, Pai Marcão, Mãe Cláudia, Bia, Davi. Mixed skin tones approved.
- Voices: Portuguese (BR), ElevenLabs IDs in the handoff doc.
- Format: studio-sitcom Shorts, 60–80 s, "something went missing and everyone blames Paçoca".
- Still to fill: tone (family / bleeped), channel handle, platforms + Buffer channel IDs, Drive folder ID, posting slots.

## Why the first attempt failed (don't repeat)
- Characters were split into torso + separate arms + eyes + brows + nose and animated in code (arm bending). Arms looked detached, "no real animation". **Banned.**
- Format v2 asked for gestures, eye animation, shake and karaoke captions, which a cut-out puppet can't do well. Fixed in format v3.
- Parts sheets were generated from the group lineup, one even on white. Every sheet now starts from a single-character reference sheet on green.

## 1. Project setup
1. Repo `tomiodaumit/foi-o-pacoca` (exists, started from `nugget-vs-humans`). Never build inside the Nugget repo.
2. add_repo: push on foi-o-pacoca, read on Nugget. Then `npm install`, `pip install --break-system-packages pocketsphinx opencv-python-headless scipy cairocffi`, `apt-get update && apt-get install -y espeak-ng`, then rebuild puppet frames (see handoff).
3. Scenes are rendered with `tools/scene.py` (vertical, Python/OpenCV). The Nugget Remotion engine is in the repo but unused.
4. Handoff doc `claude/handoff-pacoca.md` at the end of every chat; commit + push (<60 MB, never out/ or frames).

## 2. Visual style
- Style A look (approved). Thick bold outlines: humans must match Paçoca's line weight (6 px at 1680 wide).
- Art from Canva, **always on #00FF00 green (see the rule at the top)**.
- **One reference sheet per character first** (edited from lineup v3 / Paçoca style A). Every later sheet is an EDIT of that approved reference sheet.
- Human noses: small, skin-coloured, outlined; NEVER black (Canva copies Paçoca's dog nose: say so in every human prompt).
- I download full-size PNGs from Canva and attach them → `public/kit3/src/`.

## 3. Puppet (exact Nugget method)
Between frames **only the mouth changes**. Poses and expressions are whole drawings swapped on cuts.

Sheets per character (all on green):
1. **Mouthless heads**, outlined chin, spaced apart. Core cast (Paçoca, Mãe Cláudia, Pai Marcão): 12 expressions (neutral, happy, scared, suspicious, sad, determined, angry, shocked, smug, embarrassed, unimpressed, excited). Rotating cast (Dirce, Jorge, Neide, Bia, Davi): 4 (neutral, suspicious, shocked, smug).
2. **Mouth sheet** 3x3: `A B C / D E F / G H X` (A closed M/B/P, B teeth S/T/EE, C open EH/IH, D wide AH, E round OH/R, F pucker OO/W, G F/V, H L, X rest). Paçoca's is a dog mouth. **Humans: simple cartoon mouths, NO lips, no lip colour, for everyone.**
3. **Headless full-body pose sheet with arms drawn in**, ending at the collar: core cast 4 poses (sitting, pointing, hands on hips, shrug); rotating cast 2.

Build: kit_pac.py / kit_pac_body.py (Paçoca), kit_char.py / kit_char_body.py (humans).

## 4. Lip sync (Portuguese)
- `visemes_pt.py`: espeak-ng pt-br → IPA → ARPAbet → PocketSphinx forced alignment → 9 mouths, run on the **clean** clip. Approved on real Ep. 1 lines.

## 5. Editing & staging
- Vertical 1080x1920, just over 60 s, hook in first 2 s, new shot every 2–4 s with slow push-in.
- Soft cuts only (glide / 0.2 s dissolve), no jump cuts.
- **No camera or head shake, ever.** Snap zooms are the emphasis tool.
- No spoken-word captions by default; tags never over faces; handle small at top.
- Characters really sit ON furniture (on the seat's top surface, contact shadow). A pointing finger ends at the person it accuses. Props rest on things.

## 6–9. Voices, sound, publishing
ElevenLabs voices (IDs in handoff); texts in `src/text_pacoca.json`, audio in `public/audio/pacoca` + `pacoca_raw`; studio-audience pack in `public/audio/plateia` (laughs land in the gaps after jokes); room tone + music bed; estimate credits before generating; test clip before full render; contact sheet + checks before delivery; Drive copies <7.5 MB for Buffer.

## Rejected (don't suggest again)
Code-drawn characters; separate arms/eyes/brows animated in code; AI video per scene; AI lip-sync services; 3D / 2D TV-cartoon / claymation restyles; pasting mouths onto finished drawings; loudness-only lip sync; hard cuts; word-by-word captions; head/screen shake; captions over faces; floating props; drawn/coloured lips on humans; black noses on humans; any art sheet not on green.
