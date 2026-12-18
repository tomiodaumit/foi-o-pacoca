"""Posting nº 11 "O Mate da Tia Neide" (old idea Ep. 9, 2026-12-18). Format v6: adults only, 61+ s, 2 bleeps (Neide
"puta", "Porra"), faint logo, soft ending (the follow closing shot is added after the render by tools/cta_overlay.py).
Whoever talks is centred; the blame is ONE pulled-back shot with Neide and Paçoca, Neide pointing DOWN, finger short.
Cast (WHOLE Canva drawings, only the mouth moves; tools/whole_puppet.py):
  Seu Biscoito 'biscoitow' 0 call, 1 hip, 2 count, 3 shrug (MAHeFynqMiM) · 4 bag + phone, 5 pour, 6 crossed (MAHeFyXO2z4)
  Neide 'neidew' (sitting) 20 wave, 21 hand on chest, 22 flirt, 23 money (MAHeFxnKtnk, split + blue note by
        tools/spread_neide_ep11.py) · 24 empty bag, 25 point down, 26 phone (MAHeF0t_RgY)
  Paçoca 'pac' pose 0 buried to the neck in the sand mound (MAHeF-le6eE, split back/front by tools/mound_ep11.py)
Set: set_beach.png (MAHeF41aRJk). Ambience: amb_beach.wav (filtered pink noise swell, made in code).
Voices: flow edOgQnMy4azPdULfit6k (Seu Biscoito wkDh3bs87x2JfDbExAwt), cut by tools/split_takes_ep11.py (keys P11-*).
render: PYTHONPATH=tools python3 tools/scene.py ep11_mate_neide "out/Foi o Pacoca 11 O Mate da Tia Neide v1.mp4" """
import subprocess
from scene import Char, fit, img
import numpy as np

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'
BEACH = S + 'set_beach.png'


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


# the sand mound: both layers share one canvas (1506 × 582); the hole's centre is at (748, 105)
MW, MH, HOLE = 1506, 582, (748, 105)


def mound(X, Y, width):
    """back + front layers of the mound whose full image is `width` wide with its bottom centre at (X, Y);
    returns (back, front, hole centre in world)"""
    s = width / MW; out = []
    for c in ('moundb', 'moundf'):
        a = img(f'public/kit2/talk_{c}3f0_sand_X.png')[..., 3] > 128
        ys = np.nonzero(a.any(1))[0]; xs = np.nonzero(a.any(0))[0]
        x0, y0, x1, y1 = xs.min(), ys.min(), xs.max(), ys.max()
        out.append(Char(c, 0, 'sand', X + s * ((x0 + x1) / 2 - MW / 2), Y - s * (MH - 1 - y1), s * (y1 - y0)))
    return out[0], out[1], (X + s * (HOLE[0] - MW / 2), Y - s * (MH - HOLE[1]))


def scene():
    BX, NX = 715, 370                    # Seu Biscoito standing by the cooler, Neide sitting on the canga
    MX, MY, MWD = 200, 1580, 500         # the mound, front-left on the sand
    BE = {0: 'happy', 1: 'smug', 2: 'sly', 3: 'innocent', 4: 'smug', 5: 'sly', 6: 'smug', 7: 'happy'}
    NE = {20: 'happy', 21: 'shocked', 22: 'smug', 23: 'unimpressed', 24: 'shocked', 25: 'angry', 26: 'smug', 27: 'eat', 28: 'brush'}
    # each Canva sheet gets its own reference pose (the two sheets were drawn at different sizes)
    # each Canva sheet gets its own reference pose (the sheets were drawn at different sizes); 7 (handing the bag,
    # MAHeGPB9lYw) and Neide 27/28 (eating, brushing the crumbs off, MAHeGBMIeTU: static drawings, mouths drawn) are
    # one-figure sheets: they are their own reference
    B = lambda p, x=BX: W("biscoitow", p, BE[p], x, 1470, 600, *((1, 'smug') if p < 4 else (6, 'smug') if p < 7 else (7, 'happy')), shadow=(230, 20))
    N = lambda p, x=NX: W("neidew", p, NE[p], x, 1400, 420, *((21, 'shocked') if p < 24 else (26, 'smug') if p < 27 else (p, NE[p])), shadow=(300, 22))
    mb, mf, (hx0, hy0) = mound(MX, MY, MWD)
    PH = 250                              # Paçoca sitting (pose 0), his neck in the hole
    P = lambda e: fit('pac', 0, e, hx0, hy0 + 0.52 * PH, PH, 0, blink='blink')
    ST = BEACH

    def hx(ch):                                       # world x of the head (centre of the top 30% of the figure)
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        xs = np.nonzero(a[y0:y0 + int(0.3 * (y1 - y0))].any(0))[0]
        d = ((xs.min() + xs.max()) / 2 - (x0 + x1) / 2) * sc
        return ch.x - d if ch.flip else ch.x + d

    def hx_face(ch, frac=0.22):                       # the face row, not a raised arm or a stick of biscuits
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        row = y0 + int(frac * (y1 - y0))
        xs = np.nonzero(a[row])[0]; runs = np.split(xs, np.nonzero(np.diff(xs) > 2)[0] + 1); r = max(runs, key=len)
        d = (r.mean() - (x0 + x1) / 2) * sc
        return ch.x - d if ch.flip else ch.x + d

    def htop(ch):
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        return ch.y - ch.h + (np.nonzero(a.any(1))[0].min() - y0) * sc

    def frame_y(ch, z, top=None):                     # head top ~20% below the frame top, never below the set
        return min((htop(ch) if top is None else top) + 1678 / z * 0.30, 1680 - 839 / z)

    def edge(ch, side):
        x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0); return ch.x + ((x0 if side < 0 else x1) - (x0 + x1) / 2) * sc

    keys = ['P11-B%02d' % i for i in range(1, 10)] + ['P11-N%02d' % i for i in range(1, 12)] + ['P11-P01', 'P11-P02']
    L = {k: dur(A + k + '.wav') for k in keys}
    shots, audio = [], []

    def line(ch, key, at):
        audio.append((A + key + '.wav', at, 0, None, 1.0))
        return (ch, key, at, 0.0, L[key])

    # Seu Biscoito's hat is the top of his head; his stick of biscuits rises above it in pose 0, so frame from the hat
    def btop(ch):
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        col = int(round((hx_face(ch) - ch.x) / sc + (x0 + x1) / 2)) if not ch.flip else None
        ys = np.nonzero(a[:, max(0, col - 6):col + 6].any(1))[0]
        return ch.y - ch.h + (ys.min() - y0) * sc

    def say(ch, key, t, gap=0.06, tail=0.08, z=None, extra=(), **kw):
        z = z or 2.6   # characters are smaller on this wide beach set: 2.6 gives head-and-chest
        a = t + gap; x = hx_face(ch); m = 540 / z
        x = min(max(x, m), 944 - m)
        top = btop(ch) if ch.c == 'biscoitow' else None
        shots.append(dict(t0=t, t1=a + L[key] + tail, set=ST, cam=(x, frame_y(ch, z, top), z), trans=kw.pop('trans', 'dissolve'),
                          chars=list(extra) + [ch], talk=[line(ch, key, a)], **kw))
        return shots[-1]['t1']

    WIDE = (472, 1180, 1.15)
    # ---- the beach: Seu Biscoito calling out down the sand (opening: slow zoom in, no snap)
    t = say(B(0), 'P11-B01', 0.0, gap=0.05, trans=None, push=0.16)
    t = say(N(20), 'P11-N01', t)
    # wide, silent: the three of them (Paçoca already buried, nobody mentions him yet)
    shots.append(dict(t0=t, t1=t + 1.2, set=ST, cam=WIDE, trans='dissolve', push=0.03, chars=[mb, P('neutral'), mf, N(20), B(1)]))
    t += 1.2
    t = say(B(1), 'P11-B02', t)
    t = say(N(23), 'P11-N02', t)
    t = say(B(2), 'P11-B03', t)
    t = say(N(21), 'P11-N03', t, snap=(0.1, 1.1))
    t = say(B(3), 'P11-B04', t)
    t = say(N(22), 'P11-N04', t)
    t = say(B(6), 'P11-B05', t)
    t = say(N(23), 'P11-N05', t)
    t = say(B(2), 'P11-B06', t)
    t = say(N(23), 'P11-N06', t)
    # the biscoito beat (user v1: "her biscoito disappears out of nowhere"): he pours the mate, hands her the bag,
    # she eats the whole bag staring at the sea, then brushes the crumbs off onto Paçoca's head
    shots.append(dict(t0=t, t1=t + 1.2, set=ST, cam=WIDE, trans='dissolve', push=0.03, chars=[mb, P('unimpressed'), mf, N(23), B(5)]))
    t += 1.2
    bb = B(7); nmid = (hx_face(N(23)) + hx_face(bb)) / 2
    shots.append(dict(t0=t, t1=t + 1.3, set=ST, cam=(min(max(nmid, 540 / 1.6), 944 - 540 / 1.6), 1480 + 30 - 839 / 1.6, 1.6),
                      trans='cut', push=0.03, chars=[mb, P('unimpressed'), mf, N(23), bb]))
    t += 1.3
    # eating → brushing is a pose change in the SAME framing (user v2: "glitch at 0:38"): both drawings come from one
    # Canva sheet, so one scale (ref 27), and the brushing one is placed so her FACE stays exactly where it was (the
    # loose crumbs threw off the feet-centred placement); the camera holds still across the two shots
    ne = N(27)
    nb2 = W("neidew", 28, 'brush', NX, 1400, 420, 27, 'eat', shadow=(300, 22))
    nb2 = W("neidew", 28, 'brush', NX + (hx_face(ne) - hx_face(nb2)), 1400, 420, 27, 'eat', shadow=(300, 22))
    zc = 1.45; cxc = min(max((hx(P('unimpressed')) + hx_face(ne)) / 2, 540 / zc), 944 - 540 / zc); cyc = min(MY + 30 - 839 / zc, 1680 - 839 / zc)
    shots.append(dict(t0=t, t1=t + 2.6, set=ST, cam=(cxc, cyc, zc), trans='dissolve', push=0.0, chars=[mb, P('unimpressed'), mf, ne]))
    for k in range(4):
        audio.append(('public/audio/sfx/sfx_crunch.wav', t + 0.25 + 0.6 * k, 0, None, 0.5))
    t += 2.6
    shots.append(dict(t0=t, t1=t + 1.6, set=ST, cam=(cxc, cyc, zc), trans='cut', push=0.0, chars=[mb, P('blink'), mf, nb2]))
    t += 1.6
    t = say(N(24), 'P11-N07', t, snap=(0.1, 1.1))
    t = say(B(3), 'P11-B07', t)
    # N08 "Foi o Paçoca!": ONE pulled-back shot, Neide pointing DOWN at Paçoca in the sand, finger short of his head
    p_u = P('unimpressed')
    Np = N(25, 470); Np = N(25, 470 + (edge(p_u, +1) + 16 - edge(Np, -1)))
    zb = 1.45; cxb = min(max((hx(p_u) + hx_face(Np)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['P11-N08'] + 0.35, set=ST, cam=(cxb, min(MY + 30 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.03, chars=[mb, p_u, mf, Np], talk=[line(Np, 'P11-N08', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession, close and centred, gliding in
    a = t + 0.2; split = a + 3.3
    pu, ps = P('unimpressed'), P('smug')
    ptop = htop(pu)
    MED = (hx(pu), frame_y(pu, 2.2, ptop), 2.2); PCU = (hx(ps), frame_y(ps, 2.8, ptop), 2.8)
    shots.append(dict(t0=t, t1=split, set=ST, cam=MED, trans='dissolve', push=0.05, chars=[mb, pu, mf], talk=[line(pu, 'P11-P01', a)]))
    shots.append(dict(t0=split, t1=a + L['P11-P01'] + 0.3, set=ST, cam=PCU, trans='glide', glide_from=MED, push=0.04,
                      chars=[mb, ps, mf], talk=[(ps, 'P11-P01', a, 0, L['P11-P01'])]))
    t = shots[-1]['t1']
    t = say(N(22), 'P11-N09', t)
    t = say(B(4), 'P11-B08', t)
    t = say(N(26), 'P11-N10', t)
    t = say(B(1), 'P11-B09', t)
    t = say(N(26), 'P11-N11', t)
    # Paçoca to the viewer, still buried; hold on his smug face, soft fade
    a = t + 0.2; end = a + L['P11-P02']
    shots.append(dict(t0=t, t1=end + 1.8, set=ST, cam=PCU, trans='dissolve', push=0.06, chars=[mb, ps, mf], talk=[line(ps, 'P11-P02', a)]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_beach.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.35))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
