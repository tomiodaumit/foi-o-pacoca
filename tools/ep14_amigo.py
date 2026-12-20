"""Posting nº 14 "Amigo Secreto" (2026-12-20; replaces the archived "Camisa da Sorte"). Adults only, 2 bleeps (Cláudia
"porra", "Puta que pariu"), NO follow closing shot.
Cast (WHOLE Canva drawings, only the mouth moves): Neide 'neidew' 30 perfume box, 31 reading the note, 32 pointing right,
33 hotel soap (MAHeTBKVEiM); Cláudia 'maew' 40 frying pan, 41 arms crossed, 42 hand out, 43 facepalm (MAHeTFUqUWc);
Marcão 'marcaow' 40 proud, 41 shrug, 42 holding the drawer, 43 hands up (MAHeTNsAYgA) + 22 pointing down (Gatonet);
Paçoca puppet 'pac'; ending drawing Paçoca with the gift bow (MAHeTG1CQrk → talk_pac3f14_bow_X); drawer card
(MAHeTGuhcnk → cards/gaveta_as.png). Set: set_sofa_xmas.png (MAHeTL1DaYI). Voices flow oTnpy7eDUQ59gzuADn05,
tools/split_takes_amigo.py (AS-*).
render: PYTHONPATH=tools python3 tools/scene.py ep14_amigo "out/Foi o Pacoca 14 Amigo Secreto v1 raw.mp4" """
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
    NX, CX, PX, MX = 235, 720, 470, 640   # Neide left cushion, Cláudia right cushion, Paçoca middle, Marcão standing in front
    SOFA = S + 'set_sofa_xmas.png'
    NE = {30: 'shocked', 31: 'angry', 32: 'angry', 33: 'smug'}
    CE = {40: 'suspicious', 41: 'angry', 42: 'angry', 43: 'unimpressed'}
    ME = {40: 'smug', 41: 'innocent', 42: 'shocked', 43: 'worried', 22: 'angry'}
    N = lambda p, x=NX: W('neidew', p, NE[p], x, 1500, 800, 31, NE[31], shadow=(250, 22))
    C = lambda p, x=CX: W('maew', p, CE[p], x, 1500, 800, 41, CE[41], shadow=(250, 22))
    M = lambda p, x=MX: (W('marcaow', 22, ME[22], x, 1640, 920, 23, 'shocked', shadow=(250, 24)) if p == 22
                         else W('marcaow', p, ME[p], x, 1640, 860, 41, ME[41], shadow=(250, 24)))
    P = lambda pose, e, x=PX: fit('pac', pose, e, x, 1203, 350, 0, shadow=(240, 26), blink='blink')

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

    keys = [k for k in ['AS-N%02d' % i for i in range(1, 6)] + ['AS-C%02d' % i for i in range(1, 7)]
            + ['AS-M%02d' % i for i in range(1, 10)] + ['AS-P01', 'AS-P02']]
    L = {k: dur(A + k + '.wav') for k in keys}
    shots, audio = [], []

    def line(ch, key, at):
        audio.append((A + key + '.wav', at, 0, None, 1.0))
        return (ch, key, at, 0.0, L[key])

    def say(ch, key, t, gap=0.06, tail=0.08, z=2.15, dx=0, **kw):
        a = t + gap; x = min(max(hx_face(ch) + dx, 540 / z), 944 - 540 / z)
        shots.append(dict(t0=t, t1=a + L[key] + tail, set=SOFA, cam=(x, frame_y(ch, z), z), trans=kw.pop('trans', 'dissolve'),
                          chars=[ch], talk=[line(ch, key, a)], **kw))
        return shots[-1]['t1']

    def card(name, t, d, trans='dissolve'):
        shots.append(dict(t0=t, t1=t + d, card=K + name, trans=trans)); return t + d

    # cold open: Neide tearing into her present (paper rip under the first words)
    audio.append((X + 'sfx_paper.wav', 0.0, 0, None, 0.5))
    t = say(N(30), 'AS-N01', 0.0, gap=0.15, trans=None, push=0.16, z=1.9, dx=-45)   # the perfume box stays in frame
    t = say(M(40), 'AS-M01', t, z=1.75)   # his drawings have a big head: pulled back to match the others
    t = say(N(31), 'AS-N02', t, z=1.9)
    t = say(M(41), 'AS-M02', t, z=1.75)   # his drawings have a big head: pulled back to match the others
    t = say(C(41), 'AS-C01', t)
    t = say(M(40), 'AS-M03', t, z=1.75)   # his drawings have a big head: pulled back to match the others
    t = say(N(30), 'AS-N03', t, z=1.9)
    t = say(M(40), 'AS-M04', t, z=1.75)   # his drawings have a big head: pulled back to match the others
    t = say(C(40), 'AS-C02', t, z=1.75, dx=-60)           # wider: the pan she holds up is in frame
    t = say(M(41), 'AS-M05', t, z=1.75)   # his drawings have a big head: pulled back to match the others
    t = say(C(40), 'AS-C03', t, z=1.75, dx=-60)
    t = say(M(43), 'AS-M06', t, z=1.75)   # his drawings have a big head: pulled back to match the others
    t = say(N(32), 'AS-N04', t, z=1.9, dx=90)              # her pointing arm reaches frame-right
    t = say(C(42), 'AS-C04', t)
    # M07 "Foi o Paçoca!": ONE pulled-back shot, Marcão pointing DOWN, finger short of Paçoca on the floor
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Mp = M(22, 690); Mp = M(22, 690 + (edge(Pr, +1) + 15 - edge(Mp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Mp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['AS-M07'] + 0.5, set=SOFA, cam=(cxb, min(Mp.y + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Mp], talk=[line(Mp, 'AS-M07', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession; on "Debaixo da cama" (3.25 s into P01) cut to the drawer full of tagged regifts
    a = t + 0.2; cut = a + 3.25
    pu = P(5, 'unimpressed'); MED = (hx(pu), pu.y - pu.h * 0.58, 2.0); PCU = (hx(pu), pu.y - pu.h * 0.66, 2.6)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'AS-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['AS-P01'] + 0.5, card=K + 'gaveta_as.png', trans='cut'))
    audio.append((X + 'sfx_closet.wav', cut, 0, None, 0.4))
    t = shots[-1]['t1']
    t = say(C(43), 'AS-C05', t)
    t = say(M(42), 'AS-M08', t, z=1.5)                    # holding the drawer: wider so the gifts show
    t = say(N(33), 'AS-N05', t, z=1.9, dx=60)              # the soap in her raised hand
    t = say(C(43), 'AS-C06', t)
    t = say(M(40), 'AS-M09', t, z=1.75)   # his drawings have a big head: pulled back to match the others
    # Paçoca to the viewer; on "Eu?" (~6.5 s into P02) cut to him wearing the gift bow, held
    a = t + 0.2; eu = a + 6.5
    p6 = P(6, 'smug')
    shots.append(dict(t0=t, t1=eu, set=SOFA, cam=PCU, trans='dissolve', push=0.05, chars=[p6], talk=[line(p6, 'AS-P02', a)]))
    pc = Char('pac', 14, 'bow', PX, 1500, 520)             # a held drawing (its mouth is drawn): no lip sync
    shots.append(dict(t0=eu, t1=a + L['AS-P02'] + 2.0, set=SOFA, cam=(PX, 1500 - 260, 2.0), trans='cut', push=0.05, chars=[pc]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_xmas.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.35))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
