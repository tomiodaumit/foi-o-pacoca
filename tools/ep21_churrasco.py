"""Posting nº 21 "O Churrasco do Jorge" (06/01, 2026-12-22). Adults only, 2 bleeps (Davi "porra", Marcão "Puta que pariu"),
NO follow closing shot.
Cast (WHOLE Canva drawings, only the mouth moves): Jorge in the "REI DA PICANHA" apron 'jorgew' 30 picanha, 31 tongs down,
32 nervous, 33 hands up (MAHee2WgbXU); Davi sitting with his feet in the basin 'davi2w' 60 beer, 61 horrified, 62 fist
(MAHee8-15kg, noses by hand); Neide 'neidew' 40 plate, 41 asking (MAHee3GA5Bo); Marcão reuses the summer sheet 'marcaow' 70–73
(nº 18); Paçoca puppet 'pac'; ending = Paçoca in a chef's hat with sausages, TALKING (MAHee4SKO74 → talk_pac3f21_linguica_<V>).
Cards tools/cards_ep21.py (etiqueta_cj; flashback lavando_cj = MAHee6SvvOA). Set: set_churrasco_nobasin.png (MAHee7BmIVQ with
its basin painted out: Davi's drawing brings the basin). Voices flow VZy7UyFKNK8EWTRNesRa, tools/split_takes_ep21.py (CJ-*).
render: PYTHONPATH=tools python3 tools/scene.py ep21_churrasco "out/Foi o Pacoca 21 O Churrasco do Jorge v1 raw.mp4" """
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
    JX, DX, MX, NX, PX = 330, 260, 690, 690, 470
    SOFA = S + 'set_churrasco_nobasin.png'
    JE = {30: 'smug', 31: 'angry', 32: 'worried', 33: 'innocent'}
    DE = {60: 'smug', 61: 'shocked', 62: 'angry'}
    ME = {70: 'happy', 71: 'innocent', 72: 'angry', 73: 'worried'}
    NE = {40: 'happy', 41: 'suspicious'}
    J = lambda p, x=JX: W('jorgew', p, JE[p], x, 1640, 850, 33, JE[33], shadow=(250, 24))
    D = lambda p, x=DX: W('davi2w', p, DE[p], x, 1600, 880, 61, DE[61], shadow=(300, 26))
    M = lambda p, x=MX: W('marcaow', p, ME[p], x, 1640, 840, 71, ME[71], shadow=(250, 24))
    N = lambda p, x=NX: W('neidew', p, NE[p], x, 1640, 860, 40, NE[40], shadow=(250, 24))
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

    keys = ['CJ-J%02d' % i for i in range(1, 8)] + ['CJ-M%02d' % i for i in range(1, 5)] + ['CJ-D%02d' % i for i in range(1, 5)] + ['CJ-N01', 'CJ-N02', 'CJ-P01', 'CJ-P02']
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

    t = say(J(30), 'CJ-J01', 0.0, gap=0.1, trans=None, push=0.16, z=1.5)     # the picanha and tongs in frame
    t = say(M(71), 'CJ-M01', t)
    t = say(J(33), 'CJ-J02', t)
    t = say(D(60), 'CJ-D01', t, z=1.45)                                      # feet in the basin, beer
    t = say(J(30), 'CJ-J03', t, z=1.5)
    # the price tag, with Davi's D02 heard over it
    a = t + 0.4
    audio.append((A + 'CJ-D02.wav', a, 0, None, 1.0))
    shots.append(dict(t0=t, t1=a + L['CJ-D02'] + 0.3, card=K + 'etiqueta_cj.png', trans='dissolve', push=0.08))
    t = shots[-1]['t1']
    t = say(J(33), 'CJ-J04', t)
    t = say(M(73), 'CJ-M02', t, gap=0.4)
    # J05 "Foi o Paçoca!": ONE pulled-back shot, Jorge pointing the tongs DOWN, short of Paçoca on the floor
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Jp = J(31, 600); Jp = J(31, 600 + (edge(Pr, +1) + 15 - edge(Jp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Jp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['CJ-J05'] + 0.5, set=SOFA, cam=(cxb, min(Jp.y + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Jp], talk=[line(Jp, 'CJ-J05', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession; on "Aí lavou na piscina" (~4.85 s into P01) cut to Jorge scrubbing the picanha in Davi's foot basin
    a = t + 0.2; cut = a + 4.85
    pu = P(5, 'unimpressed'); MED = (hx(pu), pu.y - pu.h * 0.58, 2.0); PCU = (hx(pu), pu.y - pu.h * 0.66, 2.6)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'CJ-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['CJ-P01'] + 0.6, card=K + 'lavando_cj.png', trans='cut', push=0.06))
    audio.append((X + 'sfx_splash.wav', cut + 0.15, 0, None, 0.4))
    t = shots[-1]['t1']
    t = say(D(61), 'CJ-D03', t, z=1.45)
    t = say(M(71), 'CJ-M03', t)
    t = say(J(32), 'CJ-J06', t, gap=0.3)
    t = say(N(40), 'CJ-N01', t)
    t = say(J(32), 'CJ-J07', t, gap=0.35)
    t = say(D(62), 'CJ-D04', t, z=1.45)
    t = say(N(41), 'CJ-N02', t)
    t = say(M(73), 'CJ-M04', t, gap=0.3, tail=0.4)
    # Paçoca to the viewer; on "Eu?" (~4.9 s into P02) cut to him in the chef's hat with the sausages, still talking, held 2 s
    a = t + 0.2; eu = a + 4.9
    p6 = P(6, 'smug')
    shots.append(dict(t0=t, t1=eu, set=SOFA, cam=PCU, trans='dissolve', push=0.05, chars=[p6], talk=[line(p6, 'CJ-P02', a)]))
    pc = Char('pac', 21, 'linguica', 472, 1680, 1680)
    shots.append(dict(t0=eu, t1=a + L['CJ-P02'] + 2.0, set=SOFA, cam=(472, 840, 1.0), trans='cut', push=0.05, chars=[pc],
                      talk=[(pc, 'CJ-P02', a, 0.0, L['CJ-P02'])]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_beach.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
