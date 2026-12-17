# Handoff: Foi o Paçoca (2026-12-14, ~13:00)

Read first: "Setup prompt v2 - Foi o Pacoca" (rules, incl. the GREEN SCREEN RULE at the top), "Formato do Episodio - Foi o Pacoca" (**v4**), "Handoff - recursos existentes" (voice IDs + Paçoca's voice settings + Canva IDs).

## ⚠️ Claude decides production, the user decides design (user, 2026-12-14)
- "From now on I want you to decide": Claude makes production calls itself (take picks, staging, timing, framing) and reports what it chose. Takes are chosen by measurement (Claude can't hear): clean pauses between lines, no clipping, pitch vs the reference (Paçoca), sensible length.
- BUT visual/brand design (intro/outro cards, logo, fonts, colours, anything new the viewer sees as the show's look) is discussed with the user first: "we never talked about designing this". Show options as images, let them choose.
- Still ask before: spending credits well beyond an estimate, deleting anything, anything that can't be undone.

## ⚠️ Format v4 (user, 2026-12-14)
- **Only 2 characters per episode, 3 at most, Paçoca included.** No group montages, no chains of suspects.
- **Tone: "funny relatable"**: everyday situations Brazilian families recognise, Paçoca's honest dry dog's-eye take, clean language. Full rules + episode ideas in "Formato do Episodio" v4.

## ⚠️ Green screen (user, 2026-12-14: "everything should be on a green screen"; repeated 2026-12-15: "Remember to green screen the characters")
- EVERY character art sheet (heads, bodies/poses, props held by characters) on solid #00FF00, edge to edge. Sets and full drawn scenes are the only exception.
- **Check every Canva result's preview BEFORE sending the link to the user.** Canva often returns a white background even when the prompt says green (it happened again with Dirce's phone poses MAHd0CCTS-E on 2026-12-15). If the background is not green, run the green-fill edit first ("Keep this image exactly the same… fill the whole background with solid pure green #00FF00, edge to edge") and send only the green version's link.
- When editing an existing green sheet with the sheet as image reference, the result usually stays green, but still check.
- Canva tool results only give Claude a ~200 px preview: the user downloads the full image and sends it.
- Characters who wear green/teal (Marcão, Neide, Davi) are cut with `key_strict` (kit_pac_lib.py), not kit3_cut.key.

## Show branding (user picks, 2026-12-14)
- Title card: green #1FA055 with yellow #FFE066 rays, logo "FOI O / PAÇOCA" in **Lilita One** (public/fonts/LilitaOne-Regular.ttf, copy to ~/.fonts) yellow #FFD23F with dark-green #123B23 outline + drop shadow, **whole sitting Paçoca** (smug), dark-green pill with the episode name. End card: same, with the **smug Paçoca head** ("current design") and "Segue pro próximo!". Name tag: yellow bar (Lilita One) + dark-green tagline. All in tools/cards.py (PAL, FONT).
- Rejected: "Plantão", "Grupo da família" chat, "Retrato + carimbo" intro concepts; Montserrat logo; yellow / sky blue / caramel / pink schemes.

## Decisions (user)
- Exact Nugget puppet method: whole heads + whole poses, only the mouth moves.
- **No camera shake** anywhere (snap zooms only). No spoken-word captions by default.
- **Humans: simple cartoon mouths, NO lips.** Human noses skin-coloured, never black.
- **Staging:** characters really sit ON furniture; a pointing finger ends at the person it accuses; **a character is placed where the action is** (Dirce beside the fridge, not in the middle of the kitchen). No arm sticking out from behind another character (user flagged it): give the character a pose that fits the line instead.
- **What the dialogue says must be seen** (user: Dirce offers a biscuit in the audio → she holds a biscuit in the video).
- Eating/hand-to-mouth moments that a puppet can't do → a whole drawn Canva scene (Davi eating at the fridge).
- **No caramel smear on Davi's mouth.**
- **Paçoca's voice:** rNNT4bjZrU5AEFnkWCUO with stability 0.5, similarity 0.75, NO mood tags (reference clip public/audio/voices_ref/pacoca_reference.mp3).
- **Music level 0.11.**

## Credits (ElevenLabs, creator plan)
- ~100k left of 241k this month. Estimates run high or exact. Scribe is badly underestimated (330 per 60 s): don't use it. SFX 8/take; music 450/take; a short voice test ~20.

## Repo `tomiodaumit/foi-o-pacoca` (pushed, 6179e7a)
- Setup: `npm install`; `pip install --break-system-packages pocketsphinx opencv-python-headless scipy cairocffi`; `apt-get update && apt-get install -y espeak-ng`; `mkdir -p ~/.fonts && cp public/fonts/*.ttf ~/.fonts/ && fc-cache -f`.
- Rebuild all puppet frames (git-ignored, ~10 min): `python3 kit_pac.py && python3 kit_pac_body.py --all && for c in mae marcao dirce neide jorge bia davi; do python3 kit_char.py $c && python3 kit_char_body.py $c --all; done`.
- **Whole cast built** (frames talk_<c>3h_<expr>_<V>.png heads, talk_<c>3f<pose>_<expr>_<V>.png bodies):
  - pac (Paçoca): 12 expr; poses 0 sit, 1 paw on chest, 2 lying, 3 standing 3/4 right.
  - mae: 12 expr; 0 sit, 1 point frame-left + hand on hip, 2 hands on hips, 3 shrug.
  - marcao: 12 expr; 0 sit, 1 point frame-left + hand on belly, 2 hands on hips, 3 shrug.
  - dirce: neutral, suspicious, shocked, smug; 0 standing hands clasped, 1 sitting hands in lap, **2 sitting offering a biscuit frame-left** (sheet dirce_bodies3.png = old sheet + MAHdt8H5a-I).
  - neide: neutral, suspicious, shocked, smug; 0 sitting gossip hand, 1 standing with phone.
  - jorge: neutral, offended, shocked, smug; 0 sitting + skewer, 1 standing + skewer.
  - bia: bored, suspicious, shocked, smug; 0 sitting with phone, 1 standing with phone.
  - davi: innocent, suspicious, shocked, smug; 0 sitting pointing frame-left, 1 standing with the caramel fork, **2 sitting hands on knees** (sheet davi_bodies3.png = old sheet + MAHdt8G6A7g).
- Adding a pose: edit the green body sheet in Canva with the old sheet as reference ("keep everything, redraw only the X figure, remove the other"), user downloads it, append the figure to the right of the old sheet (`np.hstack`), raise `n` in kit_char_body.py CHARS. Old poses come out identical (checked).
- Pipeline for an episode: `tools/split_takes.py` → `python3 visemes_pt.py public/audio/pacoca/<keys>.wav` → `tools/<episode>.py` with `scene()` → `python3 tools/scene.py <episode> "out/<name>.mp4"` (~6 min for 46 s). `python3 tools/cards.py` draws title/end cards and name tags.
- scene.py shot keys: t0, t1, set (per shot; any 944x1680 image, incl. a drawn scene with chars=[]), cam (cx, cy, zoom), push, snap (t in shot, factor), glide_from, trans ('dissolve'|'glide'), chars, talk, card (full-frame png), overlay (png, fade-in t, fade-out t).

## Sets (vertical 944x1680, public/kit3/src)
- set_sofa.png (MAHdoNbP6ZI): seat top y 1160–1210, cushion front 1210–1300, floor ~1460, back top ~845, cushions x 40–300 / 305–640 / 645–910.
- set_kitchen.png (MAHdoG3ghqU): open fridge left (x 0–435, base ~1010, plate on 2nd shelf y ~585), counter x 440–780, floor from ~1000.
- set_wide.png (MAHdoGl1g5o): sofa smaller and higher (seat ~770–850), rug y 985–1140.
- scene_davi_eating.png (MAHdt4IZFH4): full drawn scene, Davi beside the open fridge with the fork in his mouth.
- Staging used in Ep. 1: kitchen Dirce beside the fridge (545, 1160, h800); Davi sitting (pose 2) on the middle cushion (625, 1395, h640); Dirce standing (405, 1665, h1010); Paçoca lying on the floor (150, 1610, h250); Paçoca confessional (472, 1203, h400); button: Paçoca (262, 1203, h400) + Dirce pose 2 (575, 1330, h690) so the biscuit (world ~386, 920) sits in front of his snout.

## Ep. 1 "O Pudim Sumiu" v2: RENDERED, sent (out/Foi o Pacoca Ep1 O Pudim Sumiu v2.mp4, 46.6 s, 40 MB)
- Script = Claude Doc YDRSymoVE4WBgtNjaboC8D. Cast Paçoca, Vovó Dirce, Davi. Scene list tools/ep1_v4.py.
- v2 fixes (user feedback on v1): Dirce beside the fridge; Davi hands on knees while Dirce asks (points only on "Foi o Paçoca!"); Davi eating drawn scene for the reveal; Dirce holds the biscuit out to Paçoca; new title/end cards.
- Takes: Dirce B (ieqCJZFosLYKEExG58eg), Davi B (k877eZte4bbBjIUatBHb), Paçoca C (TR0gUKK0Alyq18XpnZ9A), Paçoca "Eu queria era o pudim" B (RRQ6uFyvnaLDrlaSjzML). Flow zOiwjMXtDrAmY5V99mC9.
- Runs 46 s, under the 55–70 s target. Next episodes need ~25% more dialogue.
- Not done yet: Drive upload + <7.5 MB copy for Buffer, publishing (channel handle, Buffer IDs, Drive folder unknown).

## Studio audience / music
- public/audio/plateia (user's picks): laugh_big, laugh_small, aww, gasp, applause, sting, ooh, uiii. public/audio/music/music_pacoca.wav (0.11).

## Art IDs (Canva)
- Paçoca: ref MAHdqsg3sSE; heads MAHdqoOSczQ + MAHdqplfcuo; mouths MAHdqiFYfvI; bodies MAHdqvNsaGg.
- Mãe: ref MAHdqs0KIgk; heads MAHdq0ulK8k; mouths MAHdq9RlLDE; bodies MAHdq3n_z-w.
- Marcão: ref MAHdtFADiXg; heads MAHdtNqyTLo; mouths MAHdtDUbDME; bodies MAHdtLrezSY.
- Dirce: ref MAHdtYYabD4; heads MAHdtbtMPTM; bodies MAHdtcDFjEs + biscuit pose MAHdt8H5a-I.
- Neide: ref MAHdtaIYc-M; heads MAHdtXAVsMM; bodies MAHdtRS90B4.
- Jorge: ref MAHdtWs5Sb8; heads MAHdtT6XIik; bodies MAHdtYCb26M.
- Bia: ref MAHdtaGAWz4; heads MAHdtm8PHd8; bodies MAHdtjiu5jM.
- Davi: ref MAHdtvFzsEo; heads MAHdtjq62Xo; bodies MAHdtsPxMBc + hands-on-knees pose MAHdt8G6A7g; eating scene MAHdt4IZFH4.

## Next
1. User feedback on Ep. 1 v2; fix what they flag.
2. Ep. 2 from the v4 idea list (e.g. "O Pote de Sorvete": Davi + Mãe Cláudia), 12–15 lines for ~55–60 s; check every line's action is visible with existing poses, plan new pose sheets / drawn scenes before recording.
3. Publishing setup (Drive folder, Buffer channels) once the user gives them.
