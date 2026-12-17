"""Ep. 1 "A Marmita da Bia" (test run, 2026-12-14; replaces "O Pudim Sumiu"). Format v6: adults only (Bia 22, Davi 19),
61+ s, bleeped swears, no cards / audience / name tags, faint logo, soft ending.
Script: Claude Doc S26hWHiHB3GDUMzbiPEAAN (Ep. 1). Voices: flow 5UgDtdB85qYxM73uMAqX, one take per character, cut by
tools/split_takes_marmita.py; bleeps baked with tools/bake_bleep.py (B01 "porra", V08 "caralho"); lip sync visemes_pt.py.
Story close-ups: tools/story_card.py.
render: python3 tools/scene.py ep1_marmita "out/Foi o Pacoca Ep1 A Marmita da Bia.mp4" """
import subprocess
import cv2, numpy as np
from scene import Char

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'; X = 'public/audio/sfx/'


def dur(key):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                 A + key + '.wav'], capture_output=True, text=True).stdout)


def scene():
    KIT, SOFA = S + 'set_kitchen.png', S + 'set_sofa.png'
    _fit = {}

    def fit(c, pose, e, x, y, h, ref_pose, **kw):
        # one object per (char, pose, expr): talk entries match the drawn character by identity, so a fresh copy
        # for the picture and another for the voice left the mouth still (user 2026-12-15: "Bia's mouth is not moving")
        k = (c, pose, e, x, y, h)
        if k not in _fit: _fit[k] = _fit_new(c, pose, e, x, y, h, ref_pose, **kw)
        return _fit[k]

    def _fit_new(c, pose, e, x, y, h, ref_pose, **kw):
        """same feet spot and same body scale whatever the pose: poses differ in box width (arms) and height (lean),
        so x is set from the FEET centre and h from the pose's pixel height relative to ref_pose"""
        def box(p):
            a = cv2.imread(f'public/kit2/talk_{c}3f{p}_{e}_X.png', -1)[..., 3] > 128
            ys = np.nonzero(a.any(1))[0]; xs = np.nonzero(a.any(0))[0]
            lo = a[int(ys.max() - 0.08 * (ys.max() - ys.min())):ys.max()]; fx = np.nonzero(lo.any(0))[0]
            return ys.max() - ys.min(), (xs.min() + xs.max()) / 2, (fx.min() + fx.max()) / 2
        hr, _, _ = box(ref_pose); hp, cx, fx = box(pose)
        H = h * hp / hr; sc = H / hp
        return Char(c, pose, e, x - (fx - cx) * sc, y, H, blink='blink', **kw)

    # kitchen: Bia standing right beside the open fridge (door x 0-435)
    b_fridge = fit('bia2', 2, 'shocked', 600, 1230, 900, 2, shadow=(300, 26))
    # sofa: Davi sits on the right cushion; Bia stands on the floor on the left, clear of him
    DV = (760, 1500, 840)      # adult size (was 640); feet on the floor (y 1500, in front of the sofa base), seat on the cushion
    D = lambda e: fit('davi2', 0, e, *DV, 0, shadow=(240, 22))
    # pose 1 (sheet MAHdwufYWoo): relaxed lazy point, bent elbow (user: the straight-arm point was "a little aggressive")
    davi_pt = Char('davi2', 1, 'innocent', 740, DV[1], 820, shadow=(240, 22), blink='blink')
    BS = (195, 1665, 1060)
    # Bia poses: 2 standing phone at side, 3 reading phone held up, 4 typing, 5 hand on hip + phone (sheet MAHdy97gmOg)
    B = lambda pose, e: fit('bia2', pose, e, *BS, 2, shadow=(340, 32))
    # eyes (user 2026-12-15: "her eyes do not move, Davi's eyes only look to the side"): everyone blinks; while
    # arguing they look AT each other (Bia stands left -> look_right, Davi sits right -> look_left)
    # Paçoca sits on the sofa between them (left of Davi, clear of Bia), right where Davi's finger ends
    pac_lie = Char('pac', 0, 'unimpressed', 420, 1203, 380, shadow=(250, 26))
    pac_pt = Char('pac', 0, 'unimpressed', 385, 1203, 380, shadow=(250, 26))   # blame shot: a little left, so the finger stops short
    # Paçoca's confessional: alone, sitting on the middle cushion
    pac_c = {e: Char('pac', 0, e, 472, 1203, 400, shadow=(260, 26)) for e in ['neutral', 'unimpressed', 'smug']}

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

    DCU = lambda e: head(D(e), 0.80, dx=-40, dy=150, z=1.75)      # Davi close-up
    BCU = lambda e: head(B(2, e), 0.86, dx=60, dy=110, z=1.9)        # Bia close-up (waist up)
    TWO = (480, 1130, 1.0)

    # 1 hook: kitchen, Bia at the open fridge; slow zoom in (no snap)
    t = say(b_fridge, 'EP1M-B01', (470, 820, 1.35), 0.0, set=KIT, trans=None, push=0.16, tail=0.15)   # v9 (user: "the camera jumps in on Bia"): slow push, no snap
    # 2 sofa two-shot: "Que strogonoff?" (he plays dumb, eyes up; she glares at him, hand on hip)
    t = say(D('innocent'), 'EP1M-V01', TWO, t, chars=[pac_lie, D('innocent'), B(5, 'look_right')])
    t = say(B(5, 'annoyed'), 'EP1M-B02', BCU('annoyed'), t, chars=[B(5, 'annoyed')])
    t = say(D('look_left'), 'EP1M-V02', DCU('look_left'), t)
    t = say(B(5, 'suspicious'), 'EP1M-B03', BCU('suspicious'), t, chars=[B(5, 'suspicious')])
    t = say(D('nervous'), 'EP1M-V03', DCU('nervous'), t)
    t = say(B(5, 'look_right'), 'EP1M-B04', BCU('look_right'), t, chars=[B(5, 'look_right')], tail=0.4)
    # the blame: relaxed lazy point at Paçoca, innocent face, calm two-shot with a slow push, finger short of Paçoca
    t = say(davi_pt, 'EP1M-V04', (515, 1090, 1.1), t, chars=[pac_pt, davi_pt], push=0.03)
    t = say(B(5, 'look_right'), 'EP1M-B05', TWO, t, chars=[pac_lie, D('nervous'), B(5, 'look_right')])
    t = say(D('smug'), 'EP1M-V05', DCU('smug'), t, snap=(0.06 + 0.9, 1.12))
    t = say(B(5, 'annoyed'), 'EP1M-B06', BCU('annoyed'), t, chars=[B(5, 'annoyed')], snap=(0.06 + 0.9, 1.12))
    t = say(D('nervous'), 'EP1M-V06', DCU('nervous'), t, tail=0.3)
    # (no Paçoca reaction shot here: it flashed for 0.6 s just before the confessional, user 2026-12-15)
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
    # she holds the phone up and reads it (pose 3, eyes down at the screen), then the screen fills the frame
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=BCU('reading'), trans='dissolve', chars=[B(3, 'reading')],
                      talk=[line(B(3, 'reading'), 'EP1M-B07', a)]))
    shots.append(dict(t0=cut, t1=a + L['EP1M-B07'] + 0.35, card=K + 'story_marmita.png', trans='dissolve'))
    t = shots[-1]['t1']
    t = say(D('look_left'), 'EP1M-V07', DCU('look_left'), t)
    t = say(B(3, 'smug'), 'EP1M-B08', BCU('smug'), t, chars=[B(3, 'smug')], snap=(0.06 + L['EP1M-B08'] - 0.55, 1.15))
    # "Vou responder o story." -> she types (pose 4, eyes on the phone); typing sound starts here
    audio.append((X + 'sfx_typing.wav', t + 0.3, 0, 1.4, 0.3))
    t = say(B(4, 'reading'), 'EP1M-B09', BCU('reading'), t, chars=[B(4, 'reading')], tail=0.25)
    t = say(D('shocked'), 'EP1M-V08', DCU('shocked'), t, snap=(0.06 + 1.12, 1.18))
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
