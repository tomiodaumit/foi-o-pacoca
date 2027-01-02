"""Posting nº 27 "Visita da Sogra" (12/01, 2027-01-02). Adults only, 2 bleeps (Cláudia "Porra", Dirce "Puta merda"),
NO follow closing shot. Set: set_sofa.png, amb_living.
Cast (WHOLE Canva drawings, only the mouth moves): Cláudia sitting in the yellow flowered dress 'maew' 100 sweet (scared),
101 point down-left (scared), 102 hand on chest (smug), 103 polite (suspicious) (MAHfVXy21eQ → mae_sogra.png, specks painted out);
Marcão reuses his nº 23 tank-top drawings 'marcaow' 90–93; Dona Dirce (Marcão's mother) 'dircew' 0 arrive + suitcase (happy),
1 hip (smug), 2 finger (suspicious), 3 phone (happy) (MAHfVbl73eg → dirce_visita.png; noses 0/1 by hand);
Paçoca puppet 'pac'; ending = Paçoca at the foot of Dirce's bed with a steak, TALKING (MAHfVSbYuPo → pacoca_bife.png →
tools/end_mouths.py → talk_pac3f27_bife_<V>). Cards tools/cards_ep27.py (cancel_vs; flashback cancela_vs = MAHfVS6OHPY).
Voices flow OhRSj4VvPoimLpraHQXP (1,581 credits), tools/split_takes_ep27.py (VS-*).
render: PYTHONPATH=tools python3 tools/scene.py ep27_sogra "out/Foi o Pacoca 27 Visita da Sogra v1 raw.mp4" """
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


CUT_P01 = 1.50   # "A Cláudia cancelou a passagem" in VS-P01


def scene():
    CX, MX, PX = 260, 690, 470
    SET = S + 'set_sofa.png'
    CE = {100: 'scared', 101: 'scared', 102: 'smug', 103: 'suspicious'}
    ME = {90: 'angry', 91: 'smug', 92: 'angry', 93: 'worried'}
    DE = {0: 'happy', 1: 'smug', 2: 'suspicious', 3: 'happy'}
    C = lambda p, x=CX: W('maew', p, CE[p], x, 1500, 800, 103, CE[103], shadow=(250, 24))
    M = lambda p, x=MX: W('marcaow', p, ME[p], x, 1640, 840, 92, ME[92], shadow=(250, 24))
    D = lambda p, x=MX: W('dircew', p, DE[p], x, 1640, 760, 1, DE[1], shadow=(250, 24))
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

    keys = ['VS-M%02d' % i for i in range(1, 7)] + ['VS-C%02d' % i for i in range(1, 9)] + ['VS-D%02d' % i for i in range(1, 5)] + ['VS-P01', 'VS-P02']
    L = {k: dur(A + k + '.wav') for k in keys}
    shots, audio = [], []

    def line(ch, key, at):
        audio.append((A + key + '.wav', at, 0, None, 1.0))
        return (ch, key, at, 0.0, L[key])

    def say(ch, key, t, gap=0.06, tail=0.08, z=1.75, dx=0, **kw):
        a = t + gap; x = min(max(hx_face(ch) + dx, 540 / z), 944 - 540 / z)
        shots.append(dict(t0=t, t1=a + L[key] + tail, set=SET, cam=(x, frame_y(ch, z), z), trans=kw.pop('trans', 'dissolve'),
                          chars=[ch], talk=[line(ch, key, a)], **kw))
        return shots[-1]['t1']

    def say_then_card(ch, key, t, cut_after, name, z=1.75, gap=0.06, tail=0.4):   # cut to a close-up mid-line
        a = t + gap; cut = a + cut_after
        shots.append(dict(t0=t, t1=cut, set=SET, cam=(hx_face(ch), frame_y(ch, z), z), trans='dissolve', chars=[ch],
                          talk=[line(ch, key, a)]))
        shots.append(dict(t0=cut, t1=a + L[key] + tail, card=K + name, trans='cut', push=0.06))
        return shots[-1]['t1']

    # Davi walks in mid-selfie (slow push, no snap); shutter click on the selfie
    def card(name, t, d, sfx=None):
        shots.append(dict(t0=t, t1=t + d, card=K + name, trans='cut', push=0.06))
        if sfx: audio.append((X + sfx, t + 0.1, 0, None, 0.4))
        return t + d

    # Marcão, thrilled his mother is coming (slow push, no snap)
    t = say(M(91), 'VS-M01', 0.0, gap=0.1, trans=None, push=0.16, z=1.5)
    t = say(C(103), 'VS-C01', t)
    t = say(M(91), 'VS-M02', t)
    t = say(C(100), 'VS-C02', t)
    t = say(M(90), 'VS-M03', t, gap=0.2)
    t = card('cancel_vs.png', t, 2.4, 'sfx_ping.wav')
    t = say(C(102), 'VS-C03', t)
    t = say(M(90), 'VS-M04', t)
    # C04 "Foi o Paçoca!": ONE pulled-back shot, Cláudia on the sofa pointing DOWN-LEFT at Paçoca on the floor, finger short
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Cp = C(101, 600); Cp = C(101, 600 + (edge(Pr, +1) + 15 - edge(Cp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Cp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['VS-C04'] + 0.5, set=SET, cam=(cxb, min(Cp.y + 180 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Cp], talk=[line(Cp, 'VS-C04', a)]))
    t = shots[-1]['t1']
    # Paçoca: on "A Cláudia cancelou a passagem" cut to the 2 a.m. flashback
    a = t + 0.2; cut = a + CUT_P01
    pu = P(5, 'unimpressed'); MED = (hx(pu), min(pu.y - pu.h * 0.58, 1680 - 840 / 2.0), 2.0)
    shots.append(dict(t0=t, t1=cut, set=SET, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'VS-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['VS-P01'] + 0.5, card=K + 'cancela_vs.png', trans='cut', push=0.08))
    t = shots[-1]['t1']
    t = say(M(93), 'VS-M05', t)
    t = say(C(102), 'VS-C05', t)
    # the door: Dona Dirce arrives with her suitcase
    audio.append((X + 'sfx_door.wav', t + 0.05, 0, None, 0.5))
    t = say(D(0), 'VS-D01', t, gap=0.6)
    t = say(C(103), 'VS-C06', t)
    t = say(D(1), 'VS-D02', t)
    t = say(C(100), 'VS-C07', t)
    t = say(D(2), 'VS-D03', t)
    t = say(M(91), 'VS-M06', t)
    t = say(C(103), 'VS-C08', t, gap=0.3)
    t = say(D(3), 'VS-D04', t)
    # Paçoca's last line on the drawing of him at the foot of Dirce's bed with the steak, talking, held 2 s
    a = t + 0.2
    pc = Char('pac', 27, 'bife', 472, 1680, 1680)
    audio.append((A + 'VS-P02.wav', a, 0, None, 1.0))
    shots.append(dict(t0=t, t1=a + L['VS-P02'] + 2.0, set=SET, cam=(472, 900, 1.25), trans='dissolve', push=0.05, chars=[pc],
                      talk=[(pc, 'VS-P02', a, 0.0, L['VS-P02'])]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_living.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3))
    print('length', round(t, 2))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
