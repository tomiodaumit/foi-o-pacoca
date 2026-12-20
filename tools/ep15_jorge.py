"""Posting nº 15 "Tio Jorge no Grupo" (New Year's Eve, 2026-12-20). Adults only, 2 bleeps (Marcão "Caralho", Jorge "Puta
que pariu"), NO follow closing shot.
Cast (WHOLE Canva drawings, only the mouth moves), both in all-white New Year's Eve clothes: Jorge 'jorgew' 10 cooler,
11 hands on chest, 12 pointing down, 13 hand on neck (MAHeTWfxaAM); Marcão 'marcaow' 50 phone at chest, 51 phone out,
52 hand on head, 53 phone at belly (MAHeTV6PhaE); Paçoca puppet 'pac'; ending drawing Paçoca with 2027 glasses + flower
lei (MAHeTaZ__mE → talk_pac3f15_2027_X); flashback Jorge reading the code (MAHeTYRh1xY → cards/codigo_ep15.png);
chat cards tools/cards_ep15.py. Set: set_sofa_xmas.png. Voices flow Vqk6oaJk1fe7gpU1sCh2, tools/split_takes_ep15.py (TJ-*).
render: PYTHONPATH=tools python3 tools/scene.py ep15_jorge "out/Foi o Pacoca 15 Tio Jorge no Grupo v1 raw.mp4" """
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
    JX, MX, PX = 260, 690, 470          # Jorge standing left, Marcão standing right, Paçoca on the middle cushion
    SOFA = S + 'set_sofa_xmas.png'
    JE = {10: 'smug', 11: 'innocent', 12: 'angry', 13: 'worried'}
    ME = {50: 'shocked', 51: 'angry', 52: 'shocked', 53: 'worried'}
    J = lambda p, x=JX: W('jorgew', p, JE[p], x, 1640, 880, 11, JE[11], shadow=(250, 24))
    M = lambda p, x=MX: W('marcaow', p, ME[p], x, 1640, 860, 53, ME[53], shadow=(250, 24))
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

    keys = ['TJ-M%02d' % i for i in range(1, 10)] + ['TJ-J%02d' % i for i in range(1, 11)] + ['TJ-P01', 'TJ-P02']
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

    def over_card(name, key, t, gap=0.06, tail=0.15):    # a line heard over a phone close-up
        a = t + gap; audio.append((A + key + '.wav', a, 0, None, 1.0))
        shots.append(dict(t0=t, t1=a + L[key] + tail, card=K + name, trans='dissolve')); return shots[-1]['t1']

    t = say(M(50), 'TJ-M01', 0.0, gap=0.1, trans=None, push=0.16)
    t = say(J(11), 'TJ-J01', t)
    t = say(M(51), 'TJ-M02', t)
    audio.append((X + 'sfx_ping.wav', t + 0.05, 0, None, 0.5))
    t = over_card('chat_ep15_golpe.png', 'TJ-M03', t)
    t = say(J(11), 'TJ-J02', t)
    t = say(J(13), 'TJ-J03', t)
    t = say(M(50), 'TJ-M04', t)
    t = say(J(10), 'TJ-J04', t, z=1.6, dx=-40)             # the cooler in his hand stays in frame
    t = say(M(51), 'TJ-M05', t)
    t = say(J(10), 'TJ-J05', t, z=1.6, dx=-40)
    t = say(M(52), 'TJ-M06', t)
    # J06 "Foi o Paçoca!": ONE pulled-back shot, Jorge pointing DOWN, finger short of Paçoca on the floor
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Jp = J(12, 600); Jp = J(12, 600 + (edge(Pr, +1) + 15 - edge(Jp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Jp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['TJ-J06'] + 0.5, set=SOFA, cam=(cxb, min(Jp.y + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Jp], talk=[line(Jp, 'TJ-J06', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession; on "A moça ligou" (2.42 s into P01) cut to the flashback of Jorge reading the code
    a = t + 0.2; cut = a + 2.42
    pu = P(5, 'unimpressed'); MED = (hx(pu), pu.y - pu.h * 0.58, 2.0); PCU = (hx(pu), pu.y - pu.h * 0.66, 2.6)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'TJ-P01', a)]))
    # the flashback card holds while we HEAR Jorge reading the code to her, flirting (v2)
    j9 = a + L['TJ-P01'] + 0.35; audio.append((A + 'TJ-J09.wav', j9, 0, None, 1.0))
    shots.append(dict(t0=cut, t1=j9 + L['TJ-J09'] + 0.4, card=K + 'codigo_ep15.png', trans='cut'))
    t = shots[-1]['t1']
    t = say(M(53), 'TJ-M07', t)
    audio.append((X + 'sfx_ping.wav', t + 0.05, 0, None, 0.5))   # v2: the scammer's polished message vs the real Jorge's
    t = over_card('chat_ep15_escreve.png', 'TJ-J07', t, tail=0.6)
    # M08: on Marcão, then on "mandou" cut to Neide's Pix in the group
    a = t + 0.06; cut = a + 1.45; m8 = M(50)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=(hx_face(m8), frame_y(m8, 1.75), 1.75), trans='dissolve', chars=[m8],
                      talk=[line(m8, 'TJ-M08', a)]))
    shots.append(dict(t0=cut, t1=a + L['TJ-M08'] + 0.4, card=K + 'chat_ep15_neide.png', trans='cut'))
    audio.append((X + 'sfx_ping.wav', cut + 0.05, 0, None, 0.5))
    t = shots[-1]['t1']
    t = say(J(11), 'TJ-J08', t)
    # v2 twist: the scammer made himself admin and removed the real Jorge; cut to the group on "E te removeu"
    a = t + 0.06; cut = a + 3.6; m9 = M(53)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=(hx_face(m9), frame_y(m9, 1.75), 1.75), trans='dissolve', chars=[m9],
                      talk=[line(m9, 'TJ-M09', a)]))
    shots.append(dict(t0=cut, t1=a + L['TJ-M09'] + 0.9, card=K + 'chat_ep15_removido.png', trans='cut'))
    audio.append((X + 'sfx_ping.wav', cut + 0.05, 0, None, 0.5))
    t = shots[-1]['t1']
    t = say(J(13), 'TJ-J10', t)
    # Paçoca to the viewer; on "Eu?" (~5.0 s into P02) cut to him in 2027 glasses + flower lei, held
    a = t + 0.2; eu = a + 4.95
    p6 = P(6, 'smug')
    shots.append(dict(t0=t, t1=eu, set=SOFA, cam=PCU, trans='dissolve', push=0.05, chars=[p6], talk=[line(p6, 'TJ-P02', a)]))
    pc = Char('pac', 15, '2027', PX, 1500, 520)            # a held drawing (its mouth is drawn): no lip sync
    shots.append(dict(t0=eu, t1=a + L['TJ-P02'] + 2.0, set=SOFA, cam=(PX, 1500 - 260, 2.0), trans='cut', push=0.05, chars=[pc]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_xmas.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.35))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
