# Foi o Paçoca

Brazilian adult-humour animated Shorts (Paçoca the dog + his family), built with the Nugget puppet method:
whole drawn heads and whole poses from Canva, only the mouth moves, Portuguese lip sync, rendered by `tools/scene.py`.

## Start of every chat
Read the Claude Project "Foi o Paçoca" docs: `claude/Handoff - recursos existentes.md` (latest state, voices,
Canva IDs, per-episode notes), `claude/handoff-pacoca.md`, `claude/Formato do Episodio - Foi o Pacoca.md`,
`claude/estrategia-monetizacao.md`.

## Green screen: ALWAYS (user, 2026-12-14, 2026-12-15 and again 2026-12-17)
- EVERY Canva image of a character is on solid pure green #00FF00, edge to edge, with nothing green on the
  character: heads, poses, whole drawings, props a character holds, AND new-character DESIGN OPTIONS / reference
  sheets (user 2026-12-17: "You forgot about the green screen" on Jurandir's design options). Write "background solid
  pure green #00FF00 edge to edge" in every character prompt. Only sets and full drawn scenes are not on green.
- Check each Canva result's preview before giving the user the link. Canva often returns a WHITE background even
  when asked for green: then run the green-fill edit ("Keep this image exactly the same… fill the whole background
  with solid pure green #00FF00, edge to edge") and send only the green version.
- Characters who wear green/teal (Marcão, Neide, Davi) are keyed with `strict_key=True` in kit_char_body.py.

## Other standing rules
- **No follow / subscribe closing shot** (user 2026-12-18 19:55: "no more ending scenes saying follow us"): episodes end on Paçoca's last beat, as rendered. Don't run tools/cta_overlay.py build on new episodes.
- Make as many Canva sheets as an episode needs (every gesture, prop in hand, gaze); batch the links per episode.
- Blink / gaze heads are derived from the character's own neutral head with `tools/derive_eyes.py` (Canva-made
  gaze heads drift in eye style).
- Adults only (Bia 22, Davi 19), adult humour, 2–3 swears per episode, bleeped (`tools/bake_bleep.py ... 0.2`).
- 61+ s per episode; no title/end cards, no audience, no name tags, faint logo, soft ending.
- Paçoca: voice rNNT4bjZrU5AEFnkWCUO, stability 0.4, similarity 0.75, no mood tags; he ends each episode with a
  personal line to the viewer in a personality pose. Whenever Paçoca talks, frame him CLOSE (user 2026-12-15: head-and-chest,
  cam z ≈ 2.0, gliding to ≈ 2.6 on the punch). Props only when the story calls for them (no popcorn by default).
  Never use Paçoca body pose 1 ("chest"): it has three front legs (user 2026-12-15). Count legs on every new pose.
- **Whoever is talking is CENTRED in frame** (user 2026-12-16): every speaking shot is a close-up centred on the
  speaker (cam x = their head x, z ≈ 2.15, head-and-chest, full head with headroom; user 2026-12-16 "pull back a little"); no talking in wide shots. Place characters so a centred z 2.15
  close-up stays inside the 944-wide set (x between ~251 and ~693; the scene slides a lone speaker inside if needed). A blame point = ONE pulled-back shot with both the accuser and the accused (user 2026-12-16),
  the finger stopping short.
- Seated characters' feet touch the floor; a pointing finger stops at the person accused; no overlapping characters.
- Estimate ElevenLabs credits before generating; ask before deleting anything.

## Not in git
`out/` renders and the generated puppet frames (`public/kit2/talk_*`, `public/kit3/*_head_*`, `*_mouth_*`).

## Archived episodes (kept for later, not scheduled)
- "Camisa da Sorte" (was posting nº 14, archived by the user 2026-12-20: "doesn't really pull me in"). Video out/arquivo/, scene tools/ep14_camisa.py, voices P14-*, art in public/kit3/src (*_camisa.png, scene_lama.png). Can be revived with a new posting number.
- "Pote de Sorvete" (was posting nº 16, set aside by the user 2026-12-21: "not very funny", characters too big for the kitchen set: feet must go back to ~y 1100, h ~740). Video out/arquivo/, scene tools/ep16_sorvete.py, voices PS-*, art mae_sorvete / davi_ressaca / pacoca_sorvete / scene_davi_freezer / scene_pote_feijao. Unused fix idea: the stain on Davi's shirt + the swap twist (ice cream went into the bean pot, Marcão eats it at lunch: "o feijão hoje tá docinho").
