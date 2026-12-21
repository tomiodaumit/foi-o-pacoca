"""Posting nº 16 "Pote de Sorvete" (01/01, 2026-12-21). Adults only, 2 bleeps (Davi "porra", Cláudia "Puta merda"),
NO follow closing shot.
Cast (WHOLE Canva drawings, only the mouth moves): Cláudia 'maew' 50 holding the tub, 51 hands on hips, 52 hand out,
53 hands up (yellow house dress, MAHeUgYoeXQ); Davi 'davi2w' 20 hand on forehead, 21 shrug, 22 pointing down, 23 hands up
(hungover, in white); Paçoca puppet 'pac'; ending drawing Paçoca with an ice-cream tub (MAHeUlcIEMA → talk_pac3f16_sorvete_X);
cards: bean tub close-up (MAHeUmFONbE → cards/pote_ps.png), 4 a.m. freezer flashback (MAHeUgpwIVI → cards/freezer_ps.png).
Set: set_kitchen_closed.png. Voices flow yvzIuo2HR2tApffauGjN, tools/split_takes_ep16.py (PS-*).
render: PYTHONPATH=tools python3 tools/scene.py ep16_sorvete "out/Foi o Pacoca 16 Pote de Sorvete v1 raw.mp4" """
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
    CX, DX, PX = 280, 680, 470          # Cláudia standing left, Davi standing right, Paçoca on the floor between them
    KIT = S + 'set_kitchen_closed.png'
    CE = {50: 'angry', 51: 'angry', 52: 'suspicious', 53: 'shocked'}
    DE = {20: 'hungover', 21: 'innocent', 22: 'innocent', 23: 'shocked'}
    C = lambda p, x=CX: W('maew', p, CE[p], x, 1640, 880, 51, CE[51], shadow=(250, 24))
    D = lambda p, x=DX: W('davi2w', p, DE[p], x, 1640, 900, 23, DE[23], shadow=(250, 24))
    P = lambda pose, e, x=PX: fit('pac', pose, e, x, 1390, 330, 0,   # back by the cabinets, so his close-ups show the kitchen
                                   shadow=(240, 26), blink='blink')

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

    keys = ['PS-C%02d' % i for i in range(1, 9)] + ['PS-D%02d' % i for i in range(1, 8)] + ['PS-P01', 'PS-P02']
    L = {k: dur(A + k + '.wav') for k in keys}
    shots, audio = [], []

    def line(ch, key, at):
        audio.append((A + key + '.wav', at, 0, None, 1.0))
        return (ch, key, at, 0.0, L[key])

    def say(ch, key, t, gap=0.06, tail=0.08, z=1.75, dx=0, **kw):
        a = t + gap; x = min(max(hx_face(ch) + dx, 540 / z), 944 - 540 / z)
        shots.append(dict(t0=t, t1=a + L[key] + tail, set=KIT, cam=(x, frame_y(ch, z), z), trans=kw.pop('trans', 'dissolve'),
                          chars=[ch], talk=[line(ch, key, a)], **kw))
        return shots[-1]['t1']

    t = say(C(50), 'PS-C01', 0.0, gap=0.1, trans=None, push=0.16, z=1.6)    # the tub in her hands stays in frame
    t = say(D(20), 'PS-D01', t)
    # C02: on Cláudia, then on "Eu escondi" cut to the tub of frozen beans with its label
    a = t + 0.06; cut = a + 1.55; c2 = C(50)
    shots.append(dict(t0=t, t1=cut, set=KIT, cam=(hx_face(c2), frame_y(c2, 1.6), 1.6), trans='dissolve', chars=[c2],
                      talk=[line(c2, 'PS-C02', a)]))
    shots.append(dict(t0=cut, t1=a + L['PS-C02'] + 0.6, card=K + 'pote_ps.png', trans='cut'))
    t = shots[-1]['t1']
    t = say(D(21), 'PS-D02', t)
    t = say(C(51), 'PS-C03', t)
    t = say(D(21), 'PS-D03', t)
    t = say(C(53), 'PS-C04', t)
    t = say(D(23), 'PS-D04', t)
    t = say(C(52), 'PS-C05', t)
    # D05 "Foi o Paçoca!": ONE pulled-back shot, Davi pointing DOWN, finger short of Paçoca on the floor
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Dp = D(22, 600); Dp = D(22, 600 + (edge(Pr, +1) + 15 - edge(Dp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Dp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['PS-D05'] + 0.5, set=KIT, cam=(cxb, min(Dp.y + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Dp], talk=[line(Dp, 'PS-D05', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession; on "Quatro da manhã" (1.96 s into P01) cut to the 4 a.m. freezer flashback
    a = t + 0.2; cut = a + 1.96
    pu = P(5, 'unimpressed'); MED = (hx(pu), pu.y - pu.h * 0.58, 2.0); PCU = (hx(pu), pu.y - pu.h * 0.66, 2.6)
    shots.append(dict(t0=t, t1=cut, set=KIT, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'PS-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['PS-P01'] + 0.5, card=K + 'freezer_ps.png', trans='cut', push=0.06))
    t = shots[-1]['t1']
    t = say(C(53), 'PS-C06', t)
    t = say(D(21), 'PS-D06', t)
    t = say(C(51), 'PS-C07', t)
    t = say(D(20), 'PS-D07', t)
    t = say(C(52), 'PS-C08', t, tail=0.4)
    # Paçoca to the viewer; on "Eu?" (~5.65 s into P02) cut to him with the real tub of ice cream, held
    a = t + 0.2; eu = a + 5.65
    p6 = P(6, 'smug')
    shots.append(dict(t0=t, t1=eu, set=KIT, cam=PCU, trans='dissolve', push=0.05, chars=[p6], talk=[line(p6, 'PS-P02', a)]))
    pc = Char('pac', 16, 'sorvete', PX, 1390, 500)          # a held drawing (its mouth is drawn): no lip sync
    shots.append(dict(t0=eu, t1=a + L['PS-P02'] + 2.0, set=KIT, cam=(PX, 1390 - 250, 2.0), trans='cut', push=0.05, chars=[pc]))
    audio.append((X + 'sfx_lick.wav', eu + 0.3, 0, None, 0.5))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_living.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
