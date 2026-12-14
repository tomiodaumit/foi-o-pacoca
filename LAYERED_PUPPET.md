# Layered puppet: Nugget (approved 2026-12-06, PuppetTest9)

**This replaces the old talking-head method for Nugget in every video from now on.** Read this before touching Nugget's art. (visual-pipeline.md's older head notes, kit2_nugx.py and kit2_outfit.py are superseded.)

## Why
Old method pasted mouths onto finished drawings and cut the bandana out to fit outfits. It caused jitter, seams, halos, doubled lines and a hidden second head in full-body shots. The user rejected every patch. Now Nugget is built from separate parts; only the mouth ever changes between frames.

## Parts (Canva, all on bright green #00FF00; files in public/kit3/src/)
- Heads, original face, no mouth, outlined chin, spaced so ears don't touch: **MAHc9-j8ghI** -> nug_heads_orig.png (edit of the original expressions sheet MAHcgC6Ypvg; first try MAHc9_d7A0k had touching ears).
- Mouth shapes (9, order A B C / D E F / G H X): **MAHc9pxW-X8** -> nug_mouths.png
- Close-up outfits (complete top edges): bandana **MAHc92WZbn4** (left piece), sweater with sleeves **MAHc99GSinM** -> nug_outfits2.png / nug_sweater2.png
- Full-body headless bodies (sit+bandana, sit+sweater, box+sweater): **MAHc-EJZfx8** -> nug_bodies.png
- Rejected: the "redrawn" Canva heads MAHc9vigDlo (face too round) and the sweater-drawn sheet MAHc9ds7X-M (white halo, pasted mouths).

## Build (run in order from /home/claude/petwhatif)
1. `python3 kit3_cut.py` (mouth cells nug_mcell_*), then cut outfits (see kit3_full/kit3_build2 headers).
2. `python3 kit3_heads2.py` -> public/kit3/nug_head_0..5 + meta.json (0 neutral 1 happy 2 scared 3 suspicious 4 sad 5 determined; neck stub removed).
3. `python3 kit3_build2.py` -> close-ups talk_nug3b_* (bandana) / talk_nug3x_* (sweater).
4. `python3 kit3_full.py` -> full body talk_nug3fsb_* / talk_nug3fsx_* / talk_nug3fbx_* (head size matched to his original art by head-height share: sit 55%, box 47%; corrections in public/kit3/corr.json).
- Engine: `PUPPET3 = true` in src/Rig2.tsx (NugBust uses talk_nug3b/x; Nugget sit/box uses talk_nug3f*). Old busts kept for fallback.

## Checks before anything reaches the user
- Only the mouth area changes between frames (script check).
- Edges clean on light and dark backgrounds (no halo).
- Outfit covers chest/shoulders/arms; collar/bandana top edge complete.
- Head size matches the old episodes (ear width in close-ups; head-height share in full body).
- Every mouth on every expression: no line through it, no doubled line under the nose.
- Send a ~25 s test clip (`rangerender.mjs XmasEp 3990-4140 8100-8280 4420-4560`, `XS5 0-120`, `XS1 0-150`) before any full re-render.

## New outfit (e.g. Super Bowl jersey)
One Canva close-up outfit piece (same layout as MAHc99GSinM, complete collar, sleeves) + one headless full-body sheet in that outfit. Same scripts.

## Still to do
- Sam and the vet: parts generated and uploaded (Sam heads MAHc92tz-tM, Sam mouths MAHc96hzXgw, Sam outfits MAHc924Teus; vet bodies MAHc90gtKwQ, vet mouths MAHc90EhAEM) -> public/kit3/src/sam_*.png, vet_*.png. Not built yet.
- Other Nugget poses (stand, walk, lie, asleep, jump) still use whole old drawings (no glitch, older look).
- Render hygiene: Remotion leaves ~700 MB per render in /tmp; scripts now delete their bundle (57 GB had piled up on 12-06).
