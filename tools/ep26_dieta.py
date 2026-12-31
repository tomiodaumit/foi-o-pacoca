"""Posting nº 26 "A Dieta da Bia" (11/01, 2026-12-31). Adults only, 2 bleeps (Bia "Porra", "Puta que pariu"), NO follow
closing shot. Set: set_laje.png (day), amb_beach.
Cast (WHOLE Canva drawings, only the mouth moves): Bia in workout clothes, standing, 'bia2w' 50 DETOX bottle (happy),
51 hands on hips sniffing (suspicious), 52 furious with the juicer (angry), 53 caipirinha at her chest, eyes closed (blissful)
(MAHfPdeAMgc → bia_dieta.png; noses by hand); Davi reuses his nº 24 laje drawings 'davi2w' 80–83 / 90–93;
Paçoca puppet 'pac'; ending = Paçoca on the laje with green juice + green moustache, TALKING (MAHfPRqGXys → pacoca_suco.png,
straw shortened + Canva's lip line erased → tools/end_mouths.py → talk_pac3f26_suco_<V>).
Cards tools/cards_ep26.py (pix_db; flashback caipi_db = MAHfPbrH8BA). Voices flow fRdSdXSQExLSWF2EDEWU (749 credits),
tools/split_takes_ep26.py (DB-*).
render: PYTHONPATH=tools python3 tools/scene.py ep26_dieta "out/Foi o Pacoca 26 A Dieta da Bia v1 raw.mp4" """
import subprocess
from scene import Char, fit, img
import numpy as np

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'; X = 'public/audio/sfx/'


def dur(path):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                                capture_output=True, text=True).stdout)


def _box(c, pose, e):
    a = img(f'public/kit2/talk_{c}3f{pose}_{e}_X.png')[..., 3] > 128
    ys = np.nonzero(a.any(1))[0]; xs = np.nonzero(a.any(0))[0]
    lo = a[int(ys.max() - 0.06 * (ys.max() - ys.min())):ys.max() + 1]; fx = np.nonzero(lo.any(0))[0]
    return ys.max() - ys.min(), (xs.min() + xs.max()) / 2, (fx.min() + fx.max()) / 2


_wc = {}
def W(c, pose, e, x, y, H, ref, ref_e, **kw):
    """a whole drawing at the scale of its Canva sheet (`ref` pose is H tall), with its FEET centred on x"""
    k = (c, pose, e, x, y, H, ref, kw.get('flip'))
    if k not in _wc:
        sc = H / _box(c, ref, ref_e)[0]; hp, cx, fx = _box(c, pose, e)
        sgn = -1 if kw.get('flip') else 1
        _wc[k] = Char(c, pose, e, x - sgn * (fx - cx) * sc, y, hp * sc, **kw)
    return _wc[k]


CUT_P01 = 1.45   # "O Davi passou a madrugada" in DB-P01


def scene():
    BX, DX, PX = 260, 690, 470
    SOFA = S + 'set_laje.png'
    BE = {50: 'happy', 51: 'suspicious', 52: 'angry', 53: 'blissful'}
    DE = {80: 'smug', 81: 'smug', 82: 'innocent', 83: 'worried', 90: 'smug', 91: 'smug', 92: 'innocent', 93: 'smug'}
    B = lambda p, x=BX: W('bia2w', p, BE[p], x, 1640, 880, 51, BE[51], shadow=(250, 24))
    D = lambda p, x=DX: (W('davi2w', p, DE[p], x, 1640, 900, 92, DE[92], shadow=(250, 24)) if p >= 90 else
                         W('davi2w', p, DE[p], x, 1640, 900, 82, DE[82], shadow=(250, 24)))
    P = lambda pose, e, x=PX: fit('pac', pose, e, x, 1600, 380, 0, shadow=(240, 26), blink='blink')

    def hx(ch):
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        xs = np.nonzero(a[y0:y0 + int(0.3 * (y1 - y0))].any(0))[0]
        d = ((xs.min() + xs.max()) / 2 - (x0 + x1) / 2) * sc
        return ch.x - d if ch.flip else ch.x + d

    def hx_face(ch, frac=0.2):
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        row = y0 + int(frac * (y1 - y0))
        xs = np.nonzero(a[row])[0]; runs = np.split(xs, np.nonzero(np.diff(xs) > 2)[0] + 1); r = max(runs, key=len)
        d = (r.mean() - (x0 + x1) / 2) * sc
        return ch.x - d if ch.flip else ch.x + d

    def htop(ch):
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        return ch.y - ch.h + (np.nonzero(a.any(1))[0].min() - y0) * sc

    def frame_y(ch, z):                                # head top ~20% below the frame top, never below the set
        return min(htop(ch) + 1678 / z * 0.30, 1680 - 839 / z)

    def edge(ch, side):
        x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0); return ch.x + ((x0 if side < 0 else x1) - (x0 + x1) / 2) * sc

    keys = ['DB-B%02d' % i for i in range(1, 11)] + ['DB-D%02d' % i for i in range(1, 10)] + ['DB-P01', 'DB-P02']
    L = {k: dur(A + k + '.wav') for k in keys}
    shots, audio = [], []

    def line(ch, key, at):
        audio.append((A + key + '.wav', at, 0, None, 1.0))
        return (ch, key, at, 0.0, L[key])

    def say(ch, key, t, gap=0.06, tail=0.08, z=1.75, dx=0, **kw):
        a = t + gap; x = min(max(hx_face(ch) + dx, 540 / z), 944 - 540 / z)
        shots.append(dict(t0=t, t1=a + L[key] + tail, set=SOFA, cam=(x, frame_y(ch, z), z), trans=kw.pop('trans', 'dissolve'),
                          chars=[ch], talk=[line(ch, key, a)], **kw))
        return shots[-1]['t1']

    def say_then_card(ch, key, t, cut_after, name, z=1.75, gap=0.06, tail=0.4):   # cut to a close-up mid-line
        a = t + gap; cut = a + cut_after
        shots.append(dict(t0=t, t1=cut, set=SOFA, cam=(hx_face(ch), frame_y(ch, z), z), trans='dissolve', chars=[ch],
                          talk=[line(ch, key, a)]))
        shots.append(dict(t0=cut, t1=a + L[key] + tail, card=K + name, trans='cut', push=0.06))
        return shots[-1]['t1']

    # Davi walks in mid-selfie (slow push, no snap); shutter click on the selfie
    def card(name, t, d, sfx=None):
        shots.append(dict(t0=t, t1=t + d, card=K + name, trans='cut', push=0.06))
        if sfx: audio.append((X + sfx, t + 0.1, 0, None, 0.4))
        return t + d

    # Bia on the laje with her DETOX bottle (slow push, no snap)
    t = say(B(50), 'DB-B01', 0.0, gap=0.1, trans=None, push=0.16, z=1.5)
    t = say(D(91), 'DB-D01', t)
    t = say(B(50), 'DB-B02', t)
    t = say(D(90), 'DB-D02', t)
    t = say(B(51), 'DB-B03', t)
    t = say(D(92), 'DB-D03', t)
    t = say(B(51), 'DB-B04', t)
    t = say(D(83), 'DB-D04', t)
    t = say(B(52), 'DB-B05', t, gap=0.2)
    # D05 "Foi o Paçoca!": ONE pulled-back shot, Davi pointing DOWN, finger short of Paçoca on the floor (Bia out of frame)
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Dp = D(82, 600); Dp = D(82, 600 + (edge(Pr, +1) + 15 - edge(Dp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Dp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['DB-D05'] + 0.5, set=SOFA, cam=(cxb, min(Dp.y + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Dp], talk=[line(Dp, 'DB-D05', a)]))
    t = shots[-1]['t1']
    # Paçoca: on "O Davi passou a madrugada" cut to the flashback (CAIPI DETOX R$ 10 stand at night)
    a = t + 0.2; cut = a + CUT_P01
    pu = P(5, 'unimpressed'); MED = (hx(pu), min(pu.y - pu.h * 0.58, 1680 - 840 / 2.0), 2.0)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'DB-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['DB-P01'] + 0.5, card=K + 'caipi_db.png', trans='cut', push=0.08))
    t = shots[-1]['t1']
    t = say(B(52), 'DB-B06', t)
    t = say(D(92), 'DB-D06', t)
    t = say(B(51), 'DB-B07', t)
    t = say(D(90), 'DB-D07', t)
    t = card('pix_db.png', t, 2.6, 'sfx_ping.wav')
    t = say(B(51), 'DB-B08', t)
    t = say(D(93), 'DB-D08', t)
    t = say(B(51), 'DB-B09', t, gap=0.3)
    t = say(D(90), 'DB-D09', t)
    t = say(B(53), 'DB-B10', t, gap=0.3)
    # Paçoca's last line on the drawing of him with the green juice, talking, held 2 s
    a = t + 0.2
    pc = Char('pac', 26, 'suco', 472, 1680, 1680)
    audio.append((A + 'DB-P02.wav', a, 0, None, 1.0))
    shots.append(dict(t0=t, t1=a + L['DB-P02'] + 2.0, set=SOFA, cam=(472, 1080, 1.25), trans='dissolve', push=0.05, chars=[pc],
                      talk=[(pc, 'DB-P02', a, 0.0, L['DB-P02'])]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_beach.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3))
    print('length', round(t, 2))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
