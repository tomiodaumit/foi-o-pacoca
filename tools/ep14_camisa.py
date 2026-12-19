"""Posting nº 14 "Camisa da Sorte" (backlog idea, 2026-12-19). Format v6: adults only, 61+ s, 2 bleeps (Marcão "Caralho",
"Porra"), faint logo, soft ending, NO follow closing shot.
Cast (WHOLE Canva drawings, only the mouth moves): Marcão 'marcaow' 30 hugging the jersey, 31 searching, 32 sitting
tense, 33 fists up (MAHeMgOCfQw) + 22 pointing down (Gatonet sheet); Cláudia 'maew' 30 holding the jersey away,
31 shrug, 32 sitting arms crossed, 33 hand on chest (MAHeMqElQ3U); Paçoca puppet 'pac'; ending drawing Paçoca in the
muddy jersey (MAHeMrkQW5c → talk_pac3f13_camisa_X); backyard mud scene (MAHeMk5FZ20 → cards/lama_ep14.png).
Set: set_sofa.png. TV card tools/cards_ep14.py. Voices flow 9rndRQQ1V1EkFTg0i5FF, tools/split_takes_ep14.py (P14-*).
render: PYTHONPATH=tools python3 tools/scene.py ep14_camisa "out/Foi o Pacoca 14 Camisa da Sorte v1.mp4" """
import subprocess
from scene import Char, fit, img
import numpy as np

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'; X = 'public/audio/sfx/'
SOFA = S + 'set_sofa.png'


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
    CX, MX, PX = 250, 690, 470          # Cláudia left, Marcão right, Paçoca on the middle cushion
    CE = {30: 'suspicious', 31: 'smug', 32: 'smug', 33: 'smug'}
    ME = {30: 'happy', 31: 'shocked', 32: 'worried', 33: 'angry', 22: 'angry'}
    C = lambda p, x=CX: (W('maew', 32, CE[32], x, 1500, 800, 32, CE[32], shadow=(250, 22)) if p == 32
                         else W('maew', p, CE[p], x, 1640, 900, 33, CE[33], shadow=(250, 24)))
    M = lambda p, x=MX: (W('marcaow', 22, ME[22], x, 1640, 920, 23, 'shocked', shadow=(250, 24)) if p == 22
                         else W('marcaow', p, ME[p], x, 1640, 790, 33, ME[33], shadow=(250, 24)))   # this sheet draws him chunkier, big head: 790 matches his head size elsewhere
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

    keys = ['P14-C%02d' % i for i in range(1, 7)] + ['P14-M%02d' % i for i in range(1, 10)] + ['P14-P01', 'P14-P02']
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

    # ---- day 1: the stinking lucky jersey
    t = say(C(30, 420), 'P14-C01', 0.0, gap=0.05, trans=None, push=0.16, z=1.75, dx=-120)   # wider, left: the jersey she holds out is in frame
    t = say(M(30), 'P14-M01', t)
    t = say(C(30, 420), 'P14-C02', t, z=1.75, dx=-120)   # wider, left: the jersey she holds out is in frame
    t = say(M(30), 'P14-M02', t)
    t = say(C(30, 420), 'P14-C03', t, z=1.75, dx=-120)   # wider, left: the jersey she holds out is in frame
    t = say(M(30), 'P14-M03', t)
    # the next day: a beat on Paçoca, looking guilty-smug on the cushion
    p0 = P(0, 'smug'); PCU0 = (hx(p0), p0.y - p0.h * 0.6, 2.2)
    shots.append(dict(t0=t, t1=t + 1.3, set=SOFA, cam=PCU0, trans='dissolve', push=0.05, chars=[p0])); t += 1.3
    t = say(M(31), 'P14-M04', t, snap=(0.1, 1.1))
    t = say(C(31), 'P14-C04', t)
    t = say(M(31), 'P14-M05', t)
    t0 = t; t = card('tv_ep14_end.png', t, 1.8)
    audio.append((X + 'sfx_whistle.wav', t0 + 0.15, 0, None, 0.4))
    t = say(M(33), 'P14-M06', t, snap=(0.1, 1.1))
    t = say(C(32), 'P14-C05', t)
    t = say(M(33), 'P14-M07', t)
    # M08 "Foi o Paçoca!": ONE pulled-back shot, Marcão pointing DOWN, finger short of Paçoca on the floor
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Mp = M(22, 690); Mp = M(22, 690 + (edge(Pr, +1) + 15 - edge(Mp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Mp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['P14-M08'] + 0.5, set=SOFA, cam=(cxb, min(Mp.y + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Mp], talk=[line(Mp, 'P14-M08', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession; on "Eu só devolvi o cheiro de sorte" cut to him rolling on the jersey in the backyard mud
    a = t + 0.2; cut = a + 4.7
    pu = P(5, 'unimpressed'); MED = (hx(pu), pu.y - pu.h * 0.58, 2.0); PCU = (hx(pu), pu.y - pu.h * 0.66, 2.6)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'P14-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['P14-P01'] + 0.5, card=K + 'lama_ep14.png', trans='cut'))
    t = shots[-1]['t1']
    t = say(C(33), 'P14-C06', t)
    t = say(M(33), 'P14-M09', t, snap=(0.1, 1.1))
    # Paçoca to the viewer; on "Eu?" (4.87 s into P02) cut to him wearing the muddy jersey, held
    a = t + 0.2; eu = a + 4.84
    p6 = P(6, 'smug')
    shots.append(dict(t0=t, t1=eu, set=SOFA, cam=PCU, trans='dissolve', push=0.05, chars=[p6], talk=[line(p6, 'P14-P02', a)]))
    pc = Char('pac', 13, 'camisa', PX, 1500, 520)           # a held drawing (its mouth is drawn): no lip sync
    shots.append(dict(t0=eu, t1=a + L['P14-P02'] + 2.0, set=SOFA, cam=(PX, 1500 - 260, 2.0), trans='cut', push=0.05, chars=[pc]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_living.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.35))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
