# Foi o Paçoca: Episode Format (v6)

**v6 (user, 2026-12-14): every video is 61 seconds or longer; ADULT content: no children on screen or in the story, adult humor and adult language (bleeped).** Bia and Davi come back **as young adults** (user: "add Bia and Davi back as young adults above 18"): Bia 22, Davi 19, with new adult designs. Their old child/teen art (Canva MAHdtvFzsEo, MAHdtjq62Xo, MAHdtsPxMBc, MAHdt8G6A7g, MAHdt4IZFH4; MAHdtaGAWz4, MAHdtm8PHd8, MAHdtjiu5jM) and the frames built from it are **retired: never use them in an episode**. Ep. 1 (child Davi, 38 s) must be rebuilt with adult Davi and extended past 61 s before it is posted.
Kept from v5: no title card, no end card, no studio audience, no name tags, faint watermark, no fridge/fan hum, soft ending. Kept from v4: 2 characters per episode, 3 at most, Paçoca included. **Claude makes the production calls (takes, staging, timing) and reports them; the show's look (character designs, cards, fonts, colours, on-screen graphics) is decided with the user.**
Episode ideas for review: Claude Doc "Foi o Paçoca: 10 ideias de episódio" (https://claude.ai/artifact/S26hWHiHB3GDUMzbiPEAAN).

## Length and pacing
- **Every video 61–70 s** (user rule; also the TikTok Creator Rewards minimum). Reach it with story (more beats, a second scene, a reveal and a button), never padding or long pauses.
- **No opening title card**: the first frame is the hook, the first line starts within ~0.15 s.
- **No end card, soft ending**: hold the last shot ~2.2 s after Paçoca's last line, sound fades over 1.6 s, picture fades to black over the last 0.7 s (scene keys fade=1.6, vfade=0.7). The last line echoes the first.
- **Pauses**: no gap between lines longer than ~0.8 s; reveal shots ~1.8 s; reaction shots ~1.1 s. New shot every ~3 s.
- **Watermark**: small, faint "FOI O PAÇOCA" at the top (public/kit3/cards/bug.png: Lilita One 40 px, white, 35% opacity). The green title card is the **cover image** only.

## Tone: adult, funny, relatable
- The laugh is recognition: "that's exactly my family". Brazilians love **fofoca and futebol**: most episodes are built on one or the other.
- **Adult humor**: sex, drinking, marriage, money, revenge, embarrassment. Innuendo and adult situations between adults; nothing explicit on screen.
- **Adult language, bleeped** (user confirmed 2026-12-14): 2–3 palavrões per episode, Nugget-style bleep ([bip] in scripts).
- Paçoca: a cynical grown-up in a dog's body (like Nugget). Dry, deadpan, honest, says the quiet part out loud, sarcastic twist at the end of his lines.
- Every episode has a **"Foi o Paçoca!" moment**: a human blames the dog for something he obviously didn't do (occasionally, as a twist, he did).
- Dialogue sounds like real people talking: short lines, everyday Brazilian Portuguese.
- Everything the dialogue mentions is visible on screen.

## Cast per episode (adults only)
- **Paçoca + 1 adult** (best), or **Paçoca + 2 adults** (maximum).
- Vovó Dirce: sweet then ruthless, endless voice messages. Tia Neide: fofoca, 47 WhatsApp groups. Tio Jorge: churrasco, fake news, much younger girlfriend. Mãe Cláudia: tired, chinelo, secret boteco nights. Pai Marcão: football, sleeps through everything, blames the dog.
- **Bia (22)**: university student still living at home, always on her phone, sarcastic, dating drama, the one who fact-checks the family. **Davi (19)**: younger brother, fake-innocent, raids the fridge, bets on football, blames the dog first. Adult designs only (refs MAHdvDE6jwU Bia, MAHdvPs_lb8 Davi, pending user approval).
- Never a child in any episode.
- Characters keep clear space between them in a shot; Paçoca can sit at the front.

## Episode structure (61–70 s)

| # | Block | Time | What happens |
|---|---|---|---|
| 1 | **Hook** | 0–3 s | The relatable situation in one line, first frame, snap zoom on the punch word. |
| 2 | **The scene** | ~25–30 s | The 2–3 characters, escalating in three beats, ending on "Foi o Paçoca!". |
| 3 | **Paçoca's confessional** | ~7 s | Paçoca to camera on the sofa: the honest, adult dog's-eye take. |
| 4 | **Reveal / twist** | ~6–10 s | The truth comes out, or a second scene raises the stakes. |
| 5 | **Button** | ~8 s | One last beat that ends on Paçoca and echoes the hook; hold, soft fade out. |

## Camera rules
- Fixed places; cut between medium, close-up and reaction framings. Cut away on the punchline.
- **Snap zoom** (0.12 s) on the funniest word. **No camera or head shake, ever.**
- **Soft cuts** (0.2 s): glide (same character + set) or quick dissolve. No hard or jump cuts.
- **Confessionals**: waist-up, centred, slow push-in. No name tag.
- Never frame past the edge of a set.

## Acting rules (animation)
- Between frames **only the mouth moves**. Gesture change = a different full pose; expression change = a different whole head; both swapped on a cut.
- A pointing finger ends at the person accused. Characters really sit on furniture; props rest on things or are held in the drawn pose.
- Write scenes around existing poses (handoff-pacoca lists them). A missing gesture → a new pose sheet (edit the green body sheet in Canva) or, for eating / hand-to-face, a whole drawn Canva scene. No arm sticking out from behind another character.

## Sound
- **No studio audience / laugh track.**
- **No hum**: don't use amb_kitchen or sfx_fanhum; only amb_living, high-passed at 250 Hz (volume 0.3). Small real sounds (creaks, slurps, phone pings, neighbour shouting). Music bed at 0.11.
- ElevenLabs voices (IDs in "Handoff - recursos existentes"). **Paçoca: stability 0.5, similarity 0.75, no mood tags.** Davi's voice (aH9dyURn3WRyMnc1HS9m) was designed as a kid and Bia's (S3QfEthxt8rXchPWLdcC) as a teen: test a short clip of each and redesign as adult voices if they still sound young. Estimate credits before generating (~700 per 61–70 s episode). Each character's lines as one node with [long pause] between lines, 2 takes; Claude picks the take that splits cleanly, doesn't clip and, for Paçoca, matches the reference pitch. Bleeps added in the edit (tools/bake_bleep.py).

## Captions & graphics
- No spoken-word captions by default. **No name tags, ever.** Faint watermark only. Title card = cover image only.

## Writing checklist per episode
1. One everyday situation adult Brazilians know (fofoca or futebol first).
2. Paçoca + 1 adult (max 2). No children.
3. Escalation in three beats to "Foi o Paçoca!".
4. Paçoca's honest, adult take to camera.
5. Reveal / twist + a button that ends on Paçoca and echoes the first line.
6. 2–3 bleeped palavrões; hook in the first 2 s; every action visible; 61–70 s.
