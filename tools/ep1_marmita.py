"""Ep. 1 "A Marmita da Bia" (test run, 2026-12-14; replaces "O Pudim Sumiu"). Format v6: adults only (Bia 22, Davi 19),
61+ s, bleeped swears, no cards / audience / name tags, faint logo, soft ending.
Script: Claude Doc S26hWHiHB3GDUMzbiPEAAN (Ep. 1). Voices: flow 5UgDtdB85qYxM73uMAqX, one take per character, cut by
tools/split_takes_marmita.py; bleeps baked with tools/bake_bleep.py (B01 "porra", V08 "caralho"); lip sync visemes_pt.py.
Story close-ups: tools/story_card.py.
render: python3 tools/scene.py ep1_marmita "out/Foi o Pacoca Ep1 A Marmita da Bia.mp4" """
import subprocess
from scene import Char

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'; X = 'public/audio/sfx/'


def dur(key):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                 A + key + '.wav'], capture_output=True, text=True).stdout)


def scene():
    KIT, SOFA = S + 'set_kitchen.png', S + 'set_sofa.png'
    # kitchen: Bia standing right beside the open fridge (door x 0-435), phone in hand
    b_fridge = Char('bia2', 2, 'shocked', 600, 1230, 900, shadow=(300, 26))
    # sofa: Davi sits on the right cushion; Bia stands on the floor on the left, clear of him; Paçoca lies in front
    DV = (760, 1500, 840)      # adult size (was 640); feet on the floor (y 1500, in front of the sofa base), seat on the cushion
    davi = {e: Char('davi2', 0, e, *DV, shadow=(240, 22)) for e in ['innocent', 'suspicious', 'shocked', 'smug']}
    # pose 1 (sheet MAHdwufYWoo): relaxed lazy point, bent elbow (user: the straight-arm point was "a little aggressive").
    # Pose 1 leans back, so its box is 2% shorter (h 820 keeps him the same size) and its arm side is wider.
    davi_pt = Char('davi2', 1, 'innocent', 740, DV[1], 820, shadow=(240, 22))
    BS = (215, 1665, 1060)
    bia = {e: Char('bia2', 2, e, *BS, shadow=(340, 32)) for e in ['bored', 'suspicious', 'shocked', 'smug']}
    # Paçoca sits on the sofa between them (left of Davi, clear of Bia), right where Davi's finger ends
    pac_lie = Char('pac', 0, 'unimpressed', 420, 1203, 380, shadow=(250, 26))
    pac_pt = Char('pac', 0, 'unimpressed', 385, 1203, 380, shadow=(250, 26))   # blame shot: a little left, so the finger stops short
    # Paçoca's confessional: alone, sitting on the middle cushion
    pac_c = {e: Char('pac', 0, e, 472, 1203, 400, shadow=(260, 26)) for e in ['neutral', 'unimpressed', 'smug']}

    def head(c, f=0.86, dx=0, dy=0, z=2.0):
        x, y = c.head_world(f); return (x + dx, y + dy, z)

    keys = ['EP1M-B%02d' % i for i in range(1, 11)] + ['EP1M-V%02d' % i for i in range(1, 9)] + ['EP1M-P01', 'EP1M-P02']
    L = {k: dur(k) for k in keys}
    shots, audio = [], []

    def line(ch, key, at):
        audio.append((A + key + '.wav', at, 0, None, 1.0))
        return (ch, key, at, 0.0, L[key])

    def say(ch, key, cam, t, chars=None, gap=0.06, tail=0.06, **kw):   # tight: user wants more energy
        a = t + gap
        shots.append(dict(t0=t, t1=a + L[key] + tail, set=kw.pop('set', SOFA), cam=cam, trans=kw.pop('trans', 'dissolve'),
                          chars=chars or [ch], talk=[line(ch, key, a)], **kw))
        return shots[-1]['t1']

    DCU = lambda e: head(davi[e], 0.80, dx=-40, dy=150, z=1.75)      # Davi close-up
    BCU = lambda e: head(bia[e], 0.86, dx=60, dy=110, z=1.9)        # Bia close-up (waist up)
    TWO = (480, 1130, 1.0)

    # 1 hook: kitchen, Bia at the open fridge; snap on "strogonoff"
    t = say(b_fridge, 'EP1M-B01', (470, 820, 1.35), 0.0, set=KIT, trans=None, snap=(0.06 + 1.45, 1.15), push=0.06, tail=0.15)
    # 2 sofa two-shot: "Que strogonoff?"
    t = say(davi['innocent'], 'EP1M-V01', TWO, t, chars=[pac_lie, davi['innocent'], bia['suspicious']])
    t = say(bia['suspicious'], 'EP1M-B02', BCU('suspicious'), t, chars=[bia['suspicious']])
    t = say(davi['innocent'], 'EP1M-V02', DCU('innocent'), t)
    t = say(bia['bored'], 'EP1M-B03', BCU('bored'), t, chars=[bia['bored']])
    t = say(davi['smug'], 'EP1M-V03', DCU('smug'), t)
    t = say(bia['bored'], 'EP1M-B04', BCU('bored'), t, chars=[bia['bored']], tail=0.4)
    # Davi panics and points at Paçoca on the floor (Bia out of shot, so the arm reads clearly)
    # user 2026-12-14: the blame was "a little aggressive" -> innocent face (not shocked), no snap zoom, a calm wider
    # two-shot with a slow push, finger stopping short of Paçoca instead of in his face
    t = say(davi_pt, 'EP1M-V04', (515, 1090, 1.1), t, chars=[pac_pt, davi_pt], push=0.03)
    t = say(bia['suspicious'], 'EP1M-B05', TWO, t, chars=[pac_lie, davi['innocent'], bia['suspicious']])
    t = say(davi['smug'], 'EP1M-V05', DCU('smug'), t, snap=(0.06 + 0.9, 1.12))
    t = say(bia['bored'], 'EP1M-B06', BCU('bored'), t, chars=[bia['bored']], snap=(0.06 + 0.9, 1.12))
    t = say(davi['innocent'], 'EP1M-V06', DCU('innocent'), t, tail=0.3)
    # Paçoca on the floor, unimpressed (reaction)
    shots.append(dict(t0=t, t1=t + 0.6, set=SOFA, cam=head(pac_lie, 0.78, dx=30, dy=60, z=2.3), trans='dissolve', chars=[pac_lie]))
    t += 0.6
    # Paçoca's confessional: medium, then glide to a close-up for the punch ("Tá com fome, gata?")
    a = t + 0.2; split = a + 6.7      # glide in on "Tá com fome, gata?"
    MED = head(pac_c['neutral'], 0.7, dy=170, z=1.55); CU = head(pac_c['neutral'], 0.78, dy=60, z=2.3)
    shots.append(dict(t0=t, t1=split, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pac_c['neutral']],
                      talk=[line(pac_c['neutral'], 'EP1M-P01', a)]))
    shots.append(dict(t0=split, t1=a + L['EP1M-P01'] + 0.5, set=SOFA, cam=CU, trans='glide', glide_from=MED, push=0.04,
                      chars=[pac_c['unimpressed']], talk=[(pac_c['unimpressed'], 'EP1M-P01', a, 0, L['EP1M-P01'])]))
    t = shots[-1]['t1']
    # Bia finds the story: close-up, then the phone fills the frame from "o boy cozinhou pra mim"
    a = t + 0.15; cut = a + 3.35
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=BCU('shocked'), trans='dissolve', chars=[bia['shocked']],
                      talk=[line(bia['shocked'], 'EP1M-B07', a)]))
    shots.append(dict(t0=cut, t1=a + L['EP1M-B07'] + 0.35, card=K + 'story_marmita.png', trans='dissolve'))
    t = shots[-1]['t1']
    t = say(davi['shocked'], 'EP1M-V07', DCU('shocked'), t)
    t = say(bia['smug'], 'EP1M-B08', BCU('smug'), t, chars=[bia['smug']], snap=(0.06 + L['EP1M-B08'] - 0.55, 1.15))
    t = say(bia['smug'], 'EP1M-B09', BCU('smug'), t, chars=[bia['smug']], trans='glide', glide_from=BCU('smug'), tail=0.05)
    t = say(davi['shocked'], 'EP1M-V08', DCU('shocked'), t, snap=(0.06 + 1.12, 1.18))
    # Bia's reply, read over the phone (typing, then sent)
    a = t + 0.2
    shots.append(dict(t0=t, t1=a + L['EP1M-B10'] + 0.35, card=K + 'story_marmita_reply.png', trans='dissolve'))
    audio.append((A + 'EP1M-B10.wav', a, 0, None, 1.0))
    audio.append((X + 'sfx_typing.wav', t + 0.05, 0, 1.8, 0.35))
    audio.append((X + 'sfx_sent.wav', a + L['EP1M-B10'] + 0.05, 0, None, 0.5))
    t = shots[-1]['t1']
    # button: Paçoca to camera, smug; hold, soft fade
    a = t + 0.25
    shots.append(dict(t0=t, t1=a + L['EP1M-P02'] + 1.6, set=SOFA, cam=CU, trans='dissolve', push=0.04,
                      chars=[pac_c['smug']], talk=[line(pac_c['smug'], 'EP1M-P02', a)]))
    t = shots[-1]['t1']
    # beds: music all through; living-room tone with the hum filtered out (no kitchen bed, no fan: no hum)
    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.14, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))   # 60 s bed, looped once
    for sh in shots:
        if 'set' in sh:
            d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, 28.4 - d)
            audio.append(('public/audio/amb/amb_living.wav', sh['t0'], o, o + d, 0.3, 'highpass=f=250:poles=2,highpass=f=250:poles=2'))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
