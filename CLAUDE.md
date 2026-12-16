# Foi o Paçoca

Brazilian adult-humour animated Shorts (Paçoca the dog + his family), built with the Nugget puppet method:
whole drawn heads and whole poses from Canva, only the mouth moves, Portuguese lip sync, rendered by `tools/scene.py`.

## Start of every chat
Read the Claude Project "Foi o Paçoca" docs: `claude/Handoff - recursos existentes.md` (latest state, voices,
Canva IDs, per-episode notes), `claude/handoff-pacoca.md`, `claude/Formato do Episodio - Foi o Pacoca.md`,
`claude/estrategia-monetizacao.md`.

## Green screen: ALWAYS (user, 2026-12-14 and again 2026-12-15)
- Every character art sheet (heads, poses, props a character holds) is made in Canva on solid pure green #00FF00,
  edge to edge, with nothing green on the character. Only sets and full drawn scenes are not on green.
- Check each Canva result's preview before giving the user the link. Canva often returns a WHITE background even
  when asked for green: then run the green-fill edit ("Keep this image exactly the same… fill the whole background
  with solid pure green #00FF00, edge to edge") and send only the green version.
- Characters who wear green/teal (Marcão, Neide, Davi) are keyed with `strict_key=True` in kit_char_body.py.

## Other standing rules
- Make as many Canva sheets as an episode needs (every gesture, prop in hand, gaze); batch the links per episode.
- Blink / gaze heads are derived from the character's own neutral head with `tools/derive_eyes.py` (Canva-made
  gaze heads drift in eye style).
- Adults only (Bia 22, Davi 19), adult humour, 2–3 swears per episode, bleeped (`tools/bake_bleep.py ... 0.2`).
- 61+ s per episode; no title/end cards, no audience, no name tags, faint logo, soft ending.
- Paçoca: voice rNNT4bjZrU5AEFnkWCUO, stability 0.4, similarity 0.75, no mood tags; he ends each episode with a
  personal line to the viewer in a personality pose. Whenever Paçoca talks, frame him CLOSE (user 2026-12-15: head-and-chest,
  cam z ≈ 2.3, gliding to ≈ 3.0 on the punch). Props only when the story calls for them (no popcorn by default).
  Never use Paçoca body pose 1 ("chest"): it has three front legs (user 2026-12-15). Count legs on every new pose.
- **Whoever is talking is CENTRED in frame** (user 2026-12-16): every speaking shot is a close-up centred on the
  speaker (cam x = their head x, z ≈ 2.5, head-and-chest, full head with headroom); no talking in wide shots. Place characters so a centred z 2.5
  close-up stays inside the 944-wide set (x between ~216 and ~728). A blame point = speaker close-up, then a silent
  reaction shot of the accused with the finger entering frame and stopping short.
- Seated characters' feet touch the floor; a pointing finger stops at the person accused; no overlapping characters.
- Estimate ElevenLabs credits before generating; ask before deleting anything.

## Not in git
`out/` renders and the generated puppet frames (`public/kit2/talk_*`, `public/kit3/*_head_*`, `*_mouth_*`).
