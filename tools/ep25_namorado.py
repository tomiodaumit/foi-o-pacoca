"""Posting nº 25 "O Novo Namorado da Neide" (10/01, 2026-12-28). Adults only, 2 bleeps (Cláudia "Porra", "Puta que pariu"),
NO follow closing shot.
Cast (WHOLE Canva drawings, only the mouth moves), both sitting on the sofa: Neide 'neidew' 50 dreamy, 51 hand on bare neck,
52 point down-left (streaks in the eyes erased), 53 hand on cheek (MAHfCxBPepQ → neide_namorado.png); Cláudia, yellow dress
'maew' 90 bare ring finger, 91 crossed, 92 facepalm, 93 palm out (MAHfC95ZpwI → mae_namorado.png, noses by hand, yellow smear
on the hand painted out); Paçoca puppet 'pac'; ending = Paçoca on the sofa hugging Valdir's loafer, TALKING
(MAHfCyCPfPQ → pacoca_sapato.png, Canva's mouth line erased → tools/end_mouths.py → talk_pac3f25_sapato_<V>).
Cards tools/cards_ep25.py (pix_nn; flashback valdir_nn = MAHfC6KWFHs). Set: set_sofa.png.
Voices flow U619qdLRsAs0qAKrlAoE (617 credits), tools/split_takes_ep25.py (NN-*).
render: PYTHONPATH=tools python3 tools/scene.py ep25_namorado "out/Foi o Pacoca 25 O Novo Namorado da Neide v1 raw.mp4" """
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


CUT_P01 = 1.40   # "O Valdir abraçou" in NN-P01


def scene():
    NX, CX, PX = 260, 690, 470
    SOFA = S + 'set_sofa.png'
    NE = {50: 'dreamy', 51: 'shock', 52: 'point', 53: 'sad'}
    CE = {90: 'ring', 91: 'crossed', 92: 'facepalm', 93: 'stop'}
    N = lambda p, x=NX: W('neidew', p, NE[p], x, 1500, 800, 50, NE[50], shadow=(250, 24))
    # pose 91 gaze versions (v3, user 2026-12-28 "Claudia is always looking to her left… add eye movements"): '' = the drawing's
    # side-eye to screen right, '_n' = at Neide (screen left), '_c' = at camera; blink frame crossed_b (mae_namorado_look*.png)
    C = lambda p, g='', x=CX: W('maew', p, CE[p] + g, x, 1500, 800, 91, CE[91], shadow=(250, 24),
                                blink='crossed_b' if p == 91 else None)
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

    keys = ['NN-N%02d' % i for i in range(1, 9)] + ['NN-C%02d' % i for i in range(1, 9)] + ['NN-P01', 'NN-P02']
    L = {k: dur(A + k + '.wav') for k in keys}
    shots, audio = [], []

    def line(ch, key, at):
        audio.append((A + key + '.wav', at, 0, None, 1.0))
        return (ch, key, at, 0.0, L[key])

    def say(ch, key, t, gap=0.06, tail=0.08, z=1.75, dx=0, look=None, **kw):
        a = t + gap; x = min(max(hx_face(ch) + dx, 540 / z), 944 - 540 / z); end = a + L[key] + tail
        cam = (x, frame_y(ch, z), z); tr = kw.pop('trans', 'dissolve'); tk = line(ch, key, a)
        if not look:
            shots.append(dict(t0=t, t1=end, set=SOFA, cam=cam, trans=tr, chars=[ch], talk=[tk], **kw))
            return end
        # eye movement mid-line: same framing, the drawing swaps to another gaze version at `frac` of the line
        segs = [(t, None)] + [(a + f * L[key], g) for f, g in look]
        for i, (t0, g) in enumerate(segs):
            c = ch if g is None else C(91, g)
            t1 = segs[i + 1][0] if i + 1 < len(segs) else end
            shots.append(dict(t0=t0, t1=t1, set=SOFA, cam=cam, trans=tr if i == 0 else 'cut', chars=[c],
                              talk=[(c, key, a, 0.0, L[key])], **kw))
        return end

    def card(name, t, d, sfx=None):
        shots.append(dict(t0=t, t1=t + d, card=K + name, trans='cut', push=0.06))
        if sfx: audio.append((X + sfx, t + 0.1, 0, None, 0.4))
        return t + d

    # Neide on the sofa, in love (slow push, no snap)
    t = say(N(50), 'NN-N01', 0.0, gap=0.1, trans=None, push=0.16, z=1.5)
    t = say(C(91, '_n'), 'NN-C01', t, look=[(0.55, '_c')])
    t = say(N(50), 'NN-N02', t)
    t = say(C(91, '_c'), 'NN-C02', t)
    t = say(N(53), 'NN-N03', t)
    t = say(C(91), 'NN-C03', t, look=[(0.4, '_n')])
    t = say(N(51), 'NN-N04', t, gap=0.15)
    t = say(C(91, '_c'), 'NN-C04', t, look=[(0.5, '_n')])
    # N05 "Foi o Paçoca!": ONE pulled-back shot, Neide on the sofa pointing DOWN-LEFT at Paçoca on the floor, finger short of him
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Np = N(52, 600); Np = N(52, 600 + (edge(Pr, +1) + 15 - edge(Np, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Np)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['NN-N05'] + 0.5, set=SOFA, cam=(cxb, min(Np.y + 180 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Np], talk=[line(Np, 'NN-N05', a)]))
    t = shots[-1]['t1']
    # Paçoca: on "O Valdir abraçou" cut to the flashback (Valdir winking, sliding the necklace into his stuffed pocket)
    a = t + 0.2; cut = a + CUT_P01
    pu = P(5, 'unimpressed'); MED = (hx(pu), min(pu.y - pu.h * 0.58, 1680 - 840 / 2.0), 2.0)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'NN-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['NN-P01'] + 0.5, card=K + 'valdir_nn.png', trans='cut', push=0.08))
    t = shots[-1]['t1']
    t = say(C(91, '_n'), 'NN-C05', t)
    t = say(N(53), 'NN-N06', t)
    t = say(C(93, '_w'), 'NN-C06', t, gap=0.2)
    t = card('pix_nn.png', t, 3.8, 'sfx_ping.wav')
    t = say(N(53), 'NN-N07', t)
    t = say(C(91, '_n'), 'NN-C07', t, look=[(0.5, '_c')])
    t = say(N(50), 'NN-N08', t, gap=0.2)
    t = say(C(92), 'NN-C08', t, gap=0.2)
    # Paçoca's last line on the drawing of him on the sofa hugging Valdir's loafer, talking, held 2 s
    a = t + 0.2
    pc = Char('pac', 25, 'sapato', 472, 1680, 1680)
    audio.append((A + 'NN-P02.wav', a, 0, None, 1.0))
    shots.append(dict(t0=t, t1=a + L['NN-P02'] + 2.0, set=SOFA, cam=(472, 1000, 1.25), trans='dissolve', push=0.05, chars=[pc],
                      talk=[(pc, 'NN-P02', a, 0.0, L['NN-P02'])]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_living.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3))
    print('length', round(t, 2))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
