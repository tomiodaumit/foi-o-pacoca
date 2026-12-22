"""Posting nº 19 "Férias em Cabo Frio" (04/01, 2026-12-22). Adults only, 2 bleeps (Bia "porra", "Puta que pariu"),
NO follow closing shot.
Cast (WHOLE Canva drawings, only the mouth moves): Davi on vacation 'davi2w' 50 arms open + cooler, 51 hands up, 52 point down,
53 pointing at the basin (MAHec7kdX94 → davi_ferias_spread.png, noses by hand); Bia 'bia2w' 30 suitcase, 31 hips, 32 crossed,
33 hands up (MAHec4gLaqE); Paçoca puppet 'pac'; ending = Paçoca in sunglasses in the water tank, TALKING (MAHec0gt9IY →
talk_pac3f19_caixa_<V>, mouths placed in code). Cards tools/cards_ep19.py (anuncio_fc, avaliacoes_fc). Set: set_laje.png
(MAHec4aC_Aw). Voices flow waRkuxqZ7D1TxCV9SYKN, tools/split_takes_ep19.py (FC-*).
render: PYTHONPATH=tools python3 tools/scene.py ep19_cabofrio "out/Foi o Pacoca 19 Ferias em Cabo Frio v1 raw.mp4" """
import os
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


def scene():
    BX, DX, PX = 260, 690, 470          # Bia standing left, Davi standing right, Paçoca sitting on the rooftop floor
    SOFA = S + 'set_laje.png'
    BE = {30: 'suspicious', 31: 'angry', 32: 'annoyed', 33: 'shocked'}
    DE = {50: 'smug', 51: 'innocent', 52: 'innocent', 53: 'worried'}
    B = lambda p, x=BX: W('bia2w', p, BE[p], x, 1640, 880, 31, BE[31], shadow=(250, 24))
    D = lambda p, x=DX: W('davi2w', p, DE[p], x, 1640, 900, 51, DE[51], shadow=(250, 24))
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

    keys = ['FC-D%02d' % i for i in range(1, 9)] + ['FC-B%02d' % i for i in range(1, 9)] + ['FC-P01', 'FC-P02']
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

    def card(name, t, d, trans='dissolve'):
        shots.append(dict(t0=t, t1=t + d, card=K + name, trans=trans)); return t + d

    def say_then_card(ch, key, t, cut_after, name, z=1.75, gap=0.06, tail=0.4):   # cut to a close-up mid-line
        a = t + gap; cut = a + cut_after
        shots.append(dict(t0=t, t1=cut, set=SOFA, cam=(hx_face(ch), frame_y(ch, z), z), trans='dissolve', chars=[ch],
                          talk=[line(ch, key, a)]))
        shots.append(dict(t0=cut, t1=a + L[key] + tail, card=K + name, trans='cut'))
        return shots[-1]['t1']

    t = say(D(50), 'FC-D01', 0.0, gap=0.1, trans=None, push=0.16, z=1.45)    # arms open, the cooler in frame
    t = say(B(30), 'FC-B01', t, z=1.6)                                       # with her suitcase
    t = say(D(51), 'FC-D02', t)
    t = say(B(31), 'FC-B02', t)
    t = say(D(50), 'FC-D03', t, z=1.6)
    t = say(B(32), 'FC-B03', t)
    t = say(D(51), 'FC-D04', t)
    audio.append((X + 'sfx_ping.wav', t + 0.3, 0, None, 0.35))
    t = card('anuncio_fc.png', t, 1.8)                                       # the listing
    t = say(B(31), 'FC-B04', t)
    t = say(D(53), 'FC-D05', t, z=1.6)                                       # points at the basin
    t = say(B(32), 'FC-B05', t)
    t = say(D(51), 'FC-D06', t)
    t = say(B(31), 'FC-B06', t)
    # D07 "Foi o Paçoca!": ONE pulled-back shot, Davi pointing DOWN, finger short of Paçoca on the floor
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Dp = D(52, 600); Dp = D(52, 600 + (edge(Pr, +1) + 15 - edge(Dp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Dp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['FC-D07'] + 0.5, set=SOFA, cam=(cxb, min(Dp.y + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Dp], talk=[line(Dp, 'FC-D07', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession; on "Nem leu os comentários!" (~4.2 s into P01) cut to the reviews
    a = t + 0.2; cut = a + 4.2
    pu = P(5, 'unimpressed'); MED = (hx(pu), pu.y - pu.h * 0.58, 2.0); PCU = (hx(pu), pu.y - pu.h * 0.66, 2.6)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'FC-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['FC-P01'] + 0.6, card=K + 'avaliacoes_fc.png', trans='cut', push=0.06))
    t = shots[-1]['t1']
    t = say(B(32), 'FC-B07', t)
    t = say(D(51), 'FC-D08', t)
    t = say(B(33), 'FC-B08', t, gap=0.3, tail=0.4)
    # Paçoca to the viewer; on "Eu?" (~4.5 s into P02) cut to him in the neighbour's water tank, still talking, held 2 s
    a = t + 0.2; eu = a + 4.5
    p6 = P(6, 'smug')
    shots.append(dict(t0=t, t1=eu, set=SOFA, cam=PCU, trans='dissolve', push=0.05, chars=[p6], talk=[line(p6, 'FC-P02', a)]))
    pc = Char('pac', 19, 'caixa', 472, 1680, 1680)          # the whole tank scene as one talking drawing (mouths added in code)
    shots.append(dict(t0=eu, t1=a + L['FC-P02'] + 2.0, set=SOFA, cam=(472, 840, 1.0), trans='cut', push=0.05, chars=[pc],
                      talk=[(pc, 'FC-P02', a, 0.0, L['FC-P02'])]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_beach.wav' if os.path.exists('public/audio/amb/amb_beach.wav') else 'public/audio/amb/amb_living.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
