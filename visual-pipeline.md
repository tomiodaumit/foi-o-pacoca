# Nugget vs. Humans: visual pipeline

## STANDING RULES (from the user, apply to every video)
- **No head or camera shaking, ever** (no jitter on characters, no screen shake), unless the user agrees to it in advance for a specific moment.
- **No rule-number tracker / step numbers at the top of the video.**
- **Captions never cover a character's face** (Sam's too). Close-ups: captions above the head (top of frame). Full-body wide shots: captions below the feet. Characters lying low in frame: captions at the top. Channel handle sits at the very top, small. Tags (top ~150 px) must not sit on faces either.
- **Every video gets background sound** (room sound per scene + effects + music), added 2026-12-02. See "Sound" below.
- **When the camera is on Nugget and he's speaking, his mouth moves** (no blank stare), in every expression he talks in (user, 2026-12-02; the user will point out other moments). Other speaking characters (the vet) move their mouths too.
- **No jump cuts**: two shots in a row must not have the same framing (it reads as a glitch). Close-ups alternate between normal and 1.2x framing (ALT in RuleShorts.tsx).
- **Props must look natural** (e.g. towel folded on the seat, not a straight board) and **staging must match the words** (hiding UNDER the couch, BEHIND the plant, Sam HOLDING limp Nugget).
- Sam looks happy in his scenes unless the script says otherwise.
- **Glitch-check every render before delivery** (2026-12-03): find genuinely broken frames in the RAW render (renderer bug: stacked or tiled copies) and hold the previous frame over them (ffmpeg select+fps, no overlays), then verify against the raw. NEVER overlay re-rendered PNG stills: the overlay shifts colours (videos are full-range yuvj420p) and caused washed-out flashes in the first vet finals. Nugget's blink drawings ghost, so blinks are off; happy Nugget uses his own talking heads (talk_nug_happy_*).

## CURRENT STYLE: Version 2 "bold chibi cartoon" (chosen 2026-12-01)
Chosen after researching viral animation channels (Born in Lore, Ink Explainer, Dumb Doggo, Good Enough, Serious History): simple characters + strong repeatable format beat fancy animation. V2 = oversized head, thick clean outlines, flat bright colors, big readable expressions; Nugget keeps golden fur, brown floppy ears, red polka-dot bandana. Backgrounds drawn in the same style.

- V2 Nugget reference sheet: MAHcf2fCSYs
- V2 scene sample (car + vet sign): MAHcgAeJkY4

### V2 art kit (Canva media ids, link = https://www.canva.com/M/<id>)
1. Nugget poses (6): MAHcgCz8SXU
2. Nugget expressions (8): MAHcgC6Ypvg
3. Nugget mouths + blink (6): MAHcgKJmEkU
4. Sam poses (6): MAHcgOPH2Fo
5. Sam expressions/mouths (8): MAHcgMJgqaQ
6. Side cast (vet, Gerald, Gerald in carrier, poodle, chihuahua): MAHcgB75elI
7. BG car: MAHcgPsGwdk
8. BG living room: MAHcgCS9QT4
9. BG kitchen: MAHcgHFA90s
10. BG vet waiting room: MAHcgCFy5GU
11. BG vet exam room: MAHcgEmwLjM
12. BG vet parking lot: MAHcgAZ0JY8
13. BG bathroom (Bath Time, 2026-12-02): MAHcmrWQgqc -> public/kit2/bg_bath.png
14. BG bedroom with guest bed (Bath Time + Suitcase): MAHcmghL3m0 (v2, deeper gap; Canva drew a dog under the bed, painted out in code -> public/kit2/bg_bedroom.png; raw kept in public/kit2/src/bg_bedroom_v2_raw.png). v1 MAHcmrrZtkQ superseded (gap too shallow).
15. Wet Nugget poses (2026-12-02): MAHcmq1hYSo -> nug_wet_0 dripping in puddle, _1 mid-shake, _2 towel burrito, _3 zoomies run, _4 lying flat peeking (bed piece and shadow removed). Cut with kit2_cut_wet.py (merges into kit.json/kit2.json instead of overwriting).
Under-bed shot: see UnderBed in src/BathShorts.tsx (nug_wet_4 h=92, bottom y=620, clipped above the quilt hem y=546).
No back-facing Nugget drawing exists (Every Way "back to you" shot uses the lying pose facing camera; a Canva image would need credits).
The workspace cannot download from Canva: the user downloads full-size PNGs and uploads them.
**World/background size is 1680x944 (WW x WH)**: foreground cut-outs and SVG overlays must be drawn at WW x WH, not 1920x1080.

### Art made in code (2026-12-02/03 fixes)
- All character sprites defringed (white halo from the white cut sheet removed: edge band darkened to the outline colour). Head sprites (talk_nug_*, nug_expr_*, nug_mouth_*) restored with a soft 14 px bottom feather so no line shows on Nugget's chest.
- talk_nug_scared_0..4 and talk_nug_happy_0..4 (kit2_mouths.py bases include 'scared': nug_expr_2 and 'happy': nug_expr_1). Rig2 TALKERS = neutral, suspicious, sad, determined, scared, happy. Blinks disabled for Nugget and Sam.
- cast0_talk_0/1/2: the vet's mouth (closed smile, small open, open), VetFace in Rig2 driven by the vet's voice lines.
- sam_poses_0_happy: standing Sam with an open grin; Sam2 happy prop.
- fg_living_couch.png / fg_waiting_plant.png: cut-outs drawn over Nugget so he is under the couch / behind the plant (UnderCouch + plant_hide in RuleShorts.tsx).
- Folded towel (SVG) on the car seat; treat (Bone) 2x size; noodle scene = Sam carry pose with limp Nugget covering the box; parking_sniff = Nugget sitting facing forward and talking.

## Sound (added 2026-12-02)
- User makes sounds in ElevenLabs from prompts in the "Sound effects" tab of the Session 2 doc (29b57d57-..., tab 8fe08c90-8094). Raw files: user's Background.zip (8 amb_*, 13 sfx_*, music_loop) + music_a/b/c.mp3 (2 min each, ElevenLabs Music; prompts: a = playful/sneaky, b = warm/bouncy, c = comedic suspense).
- Prepared copies (normalized, room sounds + music made seamless): public/audio/amb/amb_<place>.wav, public/audio/sfx/sfx_*.wav, public/audio/music/music_{loop,a,b,c}.wav.
- src/Sound.tsx: AmbBed (vol 0.32 = approved; PLACE_VOL kitchen 0.5 = fridge hum at 50% per user), Sfx, MusicBed (track, vol 0.4), SCENE_PLACE, SCENE_SFX, ShotSound. Wired into RuleShort (RuleDef.music, default music_c), RecapShort, VetEpisode3 and BathEpisode. Short1 (Rule 1) uses AmbBed by hand + music mixed by ffmpeg.
- Music: approved mix level = music at volume 0.4. VET SERIES = music_c. BATH TIME = music_b (user, 2026-12-03; BATH_MUSIC constant in BathShorts.tsx, also used by BathEpisode).

## Video format (approved demo 2026-12-01: Nugget_Short_Rule1_demo_v3, 1:12 vertical)
- Vertical 1080x1920, just over 60 s (TikTok Creator Rewards needs > 1 min).
- Hook title in the first 2 s; new shot every 2-4 s with a slow push-in; no full animation.
- Lip sync on talking faces; big word-by-word captions (Anton, key words yellow), placed per the caption rule above.
- Rule card between sections; "Follow for Rule #N" end card; @NuggetvsHumans handle at the top.

## Production method
Cut-out puppet animation: a one-time art kit generated in Canva, then Claude builds every episode and Short in Remotion (/home/claude/petwhatif).
Tech: kit2_cut.py; kit2_mouths.py; src/Rig2.tsx (Nugget, NugBust, Sam2, SamBust, VetFace, Sprite; shake disabled); src/VShort.tsx; src/RuleShorts.tsx (data-driven Shorts; shot numbers v are sequential so framing alternates); captions.py; src/lipsync.json.
Render times here: a ~60-90 s Short ≈ 3.5-5 min; a ~9 min episode ≈ 29-33 min (run in the background with nohup and poll).
Glitch repair (not persistent, recreate if needed): fix2.py on the raw render flags (a) 1-3 frame runs unlike both neighbours while the neighbours match each other, (b) stacked-copy frames (vertically periodic) that jump from both neighbours, (c) any frame far more unlike both neighbours than they are unlike each other (catches tiled grids; cuts are excluded). It drops those frames with select='not(eq(n,...))',fps=30 so the previous frame repeats, timing unchanged. audit2.py compares a final with its raw (brightness shift on patched frames); flicker.py re-scans (reads orientation with ffprobe). False alarms to ignore: a rule card's pop-in overshoot and cut frames. The old repair.py (PNG overlays) is retired.
Before delivering, check stills at every flagged moment and at cuts between two close-ups.
File names: the full vet episode is Nugget_VetEpisode_Full_Final.mp4 (VetEp3 is only the internal composition id; never name files "Episode3"). "Bath3" = the third Bath Short (Bath Rule 7), not episode part 3.

## Scripts, audio and builds
- Session 2 (Bath Time episode + 3 Bath Shorts, Things Your Dog Knows #1, Every Way Part 1): Doc "Nugget — Session 2: Lines to Record (Bath Time)" 29b57d57-7db6-4bca-a758-4c0639f411c1, with "Copy and paste" and "Sound effects" tabs. Clip codes BT-*, BS1-3, TK1, EW1.
- Session 2 audio recorded 2026-12-02 (user's Script.zip, 39 mp3) -> public/audio/bath/<code>.wav; texts in src/text_bath.json. Extra clips made in code: EW1-S1..S5, BT-PREV.
- Bath week rebuilt 2026-12-03 with music B, background sound, all fixes and the new glitch check: Nugget_Bath1/TK1/Bath2/EW1/Bath3_Final.mp4 + Nugget_BathEpisode_Full_Final.mp4 (8:50) + Nugget_BathEpisode_Thumbnail.png.
- Vet series: fix list from 2026-12-02 applied; corrected finals (Rules 3-8 and the full episode re-made from raw with the new glitch check) delivered 2026-12-03. Rule 2 and Recap were already clean.
- Source: src/BathShorts.tsx, src/BathEpisode.tsx, src/Sound.tsx. Workspace does not persist: unzip nugget_core, then nugget_bath_update.zip, then the newest sound/fix zip (a zip with the 2026-12-03 changes still needs to be sent).

## Posting log
- 2026-12-02: Rule 1 Instagram went out at noon ET with the old no-sound video (left up). Rule 1 re-posted with sound + music C (Drive id 1bMx7ieSe7P-jVjXZcBPe93xTXdAlKqgu) on YouTube, TikTok and Facebook (Reel) at ~7:24 PM ET. Buffer note: a post moved to draft needs edit_post with draftId=<its id>, mode shareNow/customScheduled, saveToDraft false to go out again.
- 2026-12-03: Vet Buffer posts (32) all use clean files, same times (edit_post with only assets keeps the schedule). Drive folder "SN 1 EP 1 - 8" (u/6 folder 1w4XKV1YfGlxpW1lV50_KDdyDE4juCvws). Rule2 1ul680O2Jl0UzkbpbbVjGvKC_F7G4Eoc5, Rule3 17fJyynQqeknsjMbMwpVq9C3jPwt04MSc, Rule4 1KIyKenAir5l0sudCUs-d6fWaDnQLMO1X, Rule5 1aROaodpLYKKY5u6FQEiTefTj2H0S7tY2, Rule6 112x2E5aRHdfwTeX-59L9Gt92ht7AyFwT, Rule7 1Uo6Wqd6z3_aPfupCu0OEv4mBehpIRdxP, Rule8 1wbMnmB0zPLBVMfKtEjtPY6gTM5TFShxD, Recap 11VC6qEPZY-j6fVYjYCbVI0dEKSsC2TZo.
- 2026-12-03: Full vet episode (corrected) is **Pc4qwsDpXWY**, scheduled Dec 10 3 PM ET; earlier uploads y6waV1JMWis and sUIQi9O8E_o are deleted. Vet Rules playlist, not for kids, no paid promotion, AI use No, 8 tags, Comedy, end screen subscribe top-left + best-for-viewer video centre-left. Pin-comment reminder points to Pc4qwsDpXWY.
- 2026-12-03: Bath week in Buffer (20 posts, times from the calendar's Post times tab, captions written by Claude and offered for review). Drive folder "SN 2 EP 1 - 4" (u/6 folder 136nT4ySr_wp1ZE93jTaki0J5pAHt2FNz): Dec 11 Bath1 1H5EWLkVyQE7SAMNmg5_DJg1NlvxJur69, Dec 12 TK1 1bQJudmQL629HspVmwFucGbnguuuHsZBx, Dec 13 Bath2 1yTq9YzRborhy20Ce9RMPQ7v3rKjVVCkt, Dec 14 EW1 1Ul4hXmJtFM7WZAgSoiHOdDialDQyXrIg, Dec 15 Bath3 1x0hctQN00k9BKvBPJzDdGwqQFjCB10f6.
- 2026-12-03 (evening): Bath3 Short and full Bath episode re-made: zoomies run both ways (ping-pong, sprite flipped going left), towel shot ends at "comes off"; Rule 3 Sam wears long sleeves (kit2 sam_poses_0_happy_ls0-5, made by drawing sleeves over the arms) and rolls them up past wrist and elbow. New Bath3 Drive id 1-os--yIxoJVHK8i9PsROGnO3pONP52TG (4 Buffer posts swapped). Full Bath episode re-uploaded as **C_Qz9OdOVac** (PXJBzuztn9s deleted), Dec 13 10 AM ET, Bath Time playlist, end screen imported, pin reminder updated.
- 2026-12-03: Full Bath episode **PXJBzuztn9s**, scheduled Sun Dec 13 10 AM ET; new public playlist "Bath Time"; chapters from the title cards (0:53, 1:31, 2:32, 3:33, 4:27, 5:15, 6:19); tags, Comedy, not for kids, AI use No; end screen imported from the vet episode. Pin-comment reminders for Bath week: offered, not yet made.
- Drive files live in the user's thenuggetsurvives@gmail.com account (Chrome account index u/6). To get file IDs: open the folder at /drive/u/6/folders/<id>, double-click a file, viewer File > Open > Open in new tab; the new tab's URL holds the ID (the Chrome tool blocks reading data-id).
- YouTube Studio in Chrome may open on the personal channel: switch account to Nugget vs. Humans (channel UCsaCu8S2ZFtI6C8_3_fJbIw). Video files over ~4 MB can't be pushed into a page by Claude in Chrome, so the user picks the video file in the upload dialog and Claude fills in the rest.
- Offered, not yet done: subtitle (SRT) files for the episodes built from the script timings (captions are burned in; YouTube auto-captions will mishear words like RIIIDE and Gerald).

## Formats and money (researched 2026-12-01, user is US-based, LLC)
- Daily 60+ second vertical Shorts on YouTube, TikTok, Reels, Facebook.
- Long-form YouTube episodes 8-10 min, ~2/week, for mid-roll ads (~$2-4 RPM vs ~$0.06 for Shorts).

## Earlier versions (superseded)
- Art kit v1 (semi-realistic cartoon): MAHcbE1i6Rc and related; Ep 1 long draft v3 (5:50) used it.

## Rejected
- Code-drawn SVG characters (floating, stiff arms).
- Generating every scene as AI video (not practical).
- Abracadabrax / Clipwave connectors: text-only, no reference image, paid plans.
- Head/screen shaking, the rule-number tracker, and captions over faces (user, 2026-12-01).
