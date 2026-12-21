"""Posting nº 17 "A Dieta Começa Hoje" (02/01, 2026-12-21). Adults only, 2 bleeps (Marcão "Porra", "Caralho"),
NO follow closing shot.
Cast (WHOLE Canva drawings, only the mouth moves): Marcão 'marcaow' 60 proud with a shaker, 61 shrug, 62 pointing down,
63 hands up (blue tracksuit + headband, MAHeYZwA2Kg); Cláudia 'maew' 51 hands on hips, 52 hand out, 53 hands up
(yellow house dress, reused from Pote de Sorvete); Paçoca puppet 'pac'; ending drawing Paçoca with a headband and a
protein bar (MAHeYR1rLSk → talk_pac3f18_academia_X); cards tools/cards_ep17.py (balanca_dc, relogio_dc, academias_dc)
+ 3 a.m. pernil flashback (MAHeYYd-GDE → cards/pernil_dc.png). Set: set_sofa.png.
Voices flow azGNjnycjg8ampaObjxR, tools/split_takes_ep17.py (DC-*).
render: PYTHONPATH=tools python3 tools/scene.py ep17_dieta "out/Foi o Pacoca 17 A Dieta Comeca Hoje v1 raw.mp4" """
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
    CX, MX, PX = 260, 690, 470          # Cláudia standing left, Marcão standing right, Paçoca on the middle cushion
    SOFA = S + 'set_sofa.png'
    CE = {51: 'angry', 52: 'suspicious', 53: 'shocked'}
    ME = {60: 'smug', 61: 'innocent', 62: 'angry', 63: 'worried'}
    C = lambda p, x=CX: W('maew', p, CE[p], x, 1640, 880, 51, CE[51], shadow=(250, 24))
    M = lambda p, x=MX: W('marcaow', p, ME[p], x, 1640, 880, 61, ME[61], shadow=(250, 24))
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

    keys = ['DC-M%02d' % i for i in range(1, 9)] + ['DC-C%02d' % i for i in range(1, 8)] + ['DC-P01', 'DC-P02']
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

    t = say(M(60), 'DC-M01', 0.0, gap=0.1, trans=None, push=0.16, z=1.6)     # the shaker stays in frame
    t = say(C(51), 'DC-C01', t)
    t = say(M(61), 'DC-M02', t)
    t = say(C(52), 'DC-C02', t)
    audio.append((X + 'sfx_ping.wav', t + 0.3, 0, None, 0.35))
    t = card('balanca_dc.png', t, 1.4)                                        # 98,4 kg
    t = say(M(61), 'DC-M03', t)
    t = say(C(51), 'DC-C03', t)
    # M04 "Foi o Paçoca!": ONE pulled-back shot, Marcão pointing DOWN, finger short of Paçoca on the floor
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Mp = M(62, 600); Mp = M(62, 600 + (edge(Pr, +1) + 15 - edge(Mp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Mp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['DC-M04'] + 0.5, set=SOFA, cam=(cxb, min(Mp.y + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Mp], talk=[line(Mp, 'DC-M04', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession; on "Às três da manhã" (1.58 s into P01) cut to the 3 a.m. pernil flashback
    a = t + 0.2; cut = a + 1.58
    pu = P(5, 'unimpressed'); MED = (hx(pu), pu.y - pu.h * 0.58, 2.0); PCU = (hx(pu), pu.y - pu.h * 0.66, 2.6)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'DC-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['DC-P01'] + 0.5, card=K + 'pernil_dc.png', trans='cut', push=0.06))
    t = shots[-1]['t1']
    t = say_then_card(C(52), 'DC-C04', t, 1.45, 'relogio_dc.png')            # on "três da manhã" → her smartwatch
    t = say(M(61), 'DC-M05', t)
    t = say_then_card(C(52), 'DC-C05', t, 0.5, 'academias_dc.png')           # on "três academias" → the gym app
    t = say(M(63), 'DC-M06', t)
    t = say(C(51), 'DC-C06', t)
    t = say(M(61), 'DC-M07', t)
    t = say(C(51), 'DC-C07', t)
    t = say(M(63), 'DC-M08', t, gap=0.3, tail=0.4)
    # Paçoca to the viewer; on "Eu?" (~5.68 s into P02) cut to him with the headband and the protein bar, held
    a = t + 0.2; eu = a + 5.68
    p6 = P(6, 'smug')
    shots.append(dict(t0=t, t1=eu, set=SOFA, cam=PCU, trans='dissolve', push=0.05, chars=[p6], talk=[line(p6, 'DC-P02', a)]))
    pc = Char('pac', 18, 'academia', PX, 1500, 520)          # a held drawing (its mouth is drawn): no lip sync
    shots.append(dict(t0=eu, t1=a + L['DC-P02'] + 2.0, set=SOFA, cam=(PX, 1500 - 260, 2.0), trans='cut', push=0.05, chars=[pc]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_living.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
