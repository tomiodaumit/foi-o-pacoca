"""Posting nº 10 "O Celular do Davi" (old Ep. 10, 2026-12-18). Format v6: adults only, 61+ s, 2 bleeps (Davi "porra",
"caralho"), faint logo, soft ending (the follow closing shot is added after the render by tools/cta_overlay.py).
Whoever talks is centred (z 2.15); the blame is one pulled-back shot with Davi and Paçoca, Davi pointing DOWN, finger short.
Cast (WHOLE Canva drawings, only the mouth moves; tools/whole_puppet.py):
  Davi 'davi2w' 4 pockets shocked, 5 forehead hungover, 6 point down innocent, 7 phone shocked   (MAHeFsORbBY)
  Seu Nonato 'nonatow' 0 phone out, 1 hands on knees, 2 arms crossed smug, 3 bag of bread      (MAHeFvET-94)
  Paçoca 'pac' (lying on the cardboard; close-ups sitting); ending = pacoca_bread.png (MAHeFnGMBBs), keyed
Set: set_corner.png (MAHeFjHsgz8, morning corner, Nonato's cardboard). Close-ups: tools/cards_ep10.py.
Voices: flow ENLWgEnUZYRYhxGicBGz (Nonato 2n6rnkiE5rqcZVQJjN6G), cut by tools/split_takes_ep10.py.
render: python3 tools/scene.py ep10_celular "out/Foi o Pacoca 10 O Celular do Davi v1.mp4" """
import subprocess
from scene import Char, fit, img
import numpy as np

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'; X = 'public/audio/sfx/'
CORNER = S + 'set_corner.png'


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
    subprocess.run(['python3', 'tools/key_static.py', S + 'pacoca_bread.png', 'public/kit2/talk_pac3f10_bread_X.png'], check=True)
    FEET = 990                          # the sidewalk in front of the wall (characters are smaller here than on the street set, so close-ups use z 2.6 / Paçoca 2.4 → 3.0)
    DX, NX, PX = 250, 500, 760          # Davi by the lamp post, Nonato on his cardboard, Paçoca lying beside him
    DE = {4: 'shocked', 5: 'hungover', 6: 'innocent', 7: 'shocked'}
    NE = {0: 'neutral', 1: 'neutral', 2: 'smug', 3: 'happy'}
    D = lambda p, x=DX: W('davi2w', p, DE[p], x, FEET, 580, 4, 'shocked', shadow=(160, 16))
    N = lambda p, x=NX: W('nonatow', p, NE[p], x, 965, 300, 1, 'neutral', shadow=(190, 16))
    PL = lambda e, x=PX: fit('pac', 2, e, x, 972, 120, 0, shadow=(170, 14), blink='blink')       # lying on the cardboard
    PS = lambda e, x: fit('pac', 0, e, x, FEET, 190, 0, shadow=(150, 16), blink='blink')
    PC = lambda pose, e: fit('pac', pose, e, 640, 985, 260, 0, shadow=(190, 18), blink='blink')
    ST = CORNER
    def hx(ch):                                       # world x of the head (centre of the top 30% of the figure)
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        xs = np.nonzero(a[y0:y0 + int(0.3 * (y1 - y0))].any(0))[0]
        d = ((xs.min() + xs.max()) / 2 - (x0 + x1) / 2) * sc
        return ch.x - d if ch.flip else ch.x + d

    def hx_face(ch):                                  # the face row (hair is wide on Bia), not a raised arm
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        row = y0 + int(0.12 * (y1 - y0))
        xs = np.nonzero(a[row])[0]; runs = np.split(xs, np.nonzero(np.diff(xs) > 2)[0] + 1); r = max(runs, key=len)
        d = (r.mean() - (x0 + x1) / 2) * sc
        return ch.x - d if ch.flip else ch.x + d

    def htop(ch):
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        return ch.y - ch.h + (np.nonzero(a.any(1))[0].min() - y0) * sc

    def frame_y(ch, z):                               # head top ~20% below the frame top, never below the set
        return min(htop(ch) + 1678 / z * 0.30, 1680 - 839 / z)

    def edge(ch, side):
        x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0); return ch.x + ((x0 if side < 0 else x1) - (x0 + x1) / 2) * sc

    keys = ['EP10-D%02d' % i for i in range(1, 13)] + ['EP10-N%02d' % i for i in range(1, 8)] + ['EP10-P01', 'EP10-P02']
    L = {k: dur(A + k + '.wav') for k in keys}
    shots, audio = [], []

    def line(ch, key, at):
        audio.append((A + key + '.wav', at, 0, None, 1.0))
        return (ch, key, at, 0.0, L[key])

    def say(ch, key, t, st=CORNER, gap=0.06, tail=0.08, z=2.6, **kw):
        a = t + gap; x = hx_face(ch) if ch.c != 'pac' else hx(ch); m = 540 / z
        if not m <= x <= 944 - m:
            dx = min(max(x, m), 944 - m) - x
            ch = Char(ch.c, ch.pose, ch.expr, ch.x + dx, ch.y, ch.h, flip=ch.flip, shadow=ch.shadow, blink=ch.blink); x += dx
        shots.append(dict(t0=t, t1=a + L[key] + tail, set=st, cam=(x, frame_y(ch, z), z), trans=kw.pop('trans', 'dissolve'),
                          chars=[ch], talk=[line(ch, key, a)], **kw))
        return shots[-1]['t1']

    def card(path, key, t, upto=None, gap=0.06, pre=0.0, sfx=None):
        if sfx: audio.append((X + sfx, t, 0, None, 0.7))
        a = t + pre + gap
        t1 = (a + (upto if upto is not None else L[key]) + 0.08) if key else t + pre
        if key: audio.append((A + key + '.wav', a, 0, None, 1.0))
        shots.append(dict(t0=t, t1=t1, card=path, trans='dissolve'))
        return t1, a

    WIDE = (472, 760, 1.25)
    # ---- the corner, morning: hungover Davi patting his pockets (opening: slow zoom in, no snap)
    t = say(D(4), 'EP10-D01', 0.0, gap=0.05, trans=None, push=0.16)
    t = say(D(4), 'EP10-D02', t)
    # wide, silent: Nonato on his cardboard with a phone, Paçoca lying beside him
    shots.append(dict(t0=t, t1=t + 1.3, set=ST, cam=WIDE, trans='dissolve', push=0.03, chars=[D(5), N(0), PL('neutral')]))
    t += 1.3
    t = say(D(5), 'EP10-D03', t)
    t = say(N(0), 'EP10-N01', t)
    t = say(D(4), 'EP10-D04', t)
    t = say(N(0), 'EP10-N02', t)
    t = say(D(4), 'EP10-D05', t, snap=(0.1, 1.1))
    t = say(N(2), 'EP10-N03', t)
    t = say(D(5), 'EP10-D06', t)
    # N04 "Tá filmado...": on him, then the phone video on "Filmei pra você acreditar"
    a = t + 0.06; cut = a + 1.75
    n0 = N(0); z = 2.6
    shots.append(dict(t0=t, t1=cut, set=ST, cam=(hx_face(n0), frame_y(n0, z), z), trans='dissolve', chars=[n0], talk=[line(n0, 'EP10-N04', a)]))
    shots.append(dict(t0=cut, t1=a + L['EP10-N04'] + 1.1, card=K + 'video_ep10.png', trans='dissolve'))
    t = shots[-1]['t1']
    t = say(D(5), 'EP10-D07', t)
    # silent beat: Nonato just looks at him
    n2 = N(2); shots.append(dict(t0=t, t1=t + 1.0, set=ST, cam=(hx_face(n2), frame_y(n2, 2.6), 2.6), trans=None, chars=[n2])); t += 1.0
    # D08 "Foi o Paçoca!": ONE pulled-back shot, Davi pointing DOWN at Paçoca (sitting by the lamp), finger short
    Pb = PS('unimpressed', 170)
    Dp = D(6, 420); Dp = D(6, 420 + (edge(Pb, +1) + 14 - edge(Dp, -1)))
    zb = 1.55; cxb = min(max((hx(Pb) + hx_face(Dp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['EP10-D08'] + 0.35, set=ST, cam=(cxb, min(FEET + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.03, chars=[Pb, Dp], talk=[line(Dp, 'EP10-D08', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession, close and centred, gliding in
    a = t + 0.2; split = a + 4.3
    p5 = PC(5, 'unimpressed'); p5s = PC(5, 'smug')
    MED = (hx(p5), frame_y(p5, 2.4), 2.4); PCU = (hx(p5s), frame_y(p5s, 3.0), 3.0)
    shots.append(dict(t0=t, t1=split, set=ST, cam=MED, trans='dissolve', push=0.05, chars=[p5], talk=[line(p5, 'EP10-P01', a)]))
    shots.append(dict(t0=split, t1=a + L['EP10-P01'] + 0.3, set=ST, cam=PCU, trans='glide', glide_from=MED, push=0.04,
                      chars=[p5s], talk=[(p5s, 'EP10-P01', a, 0, L['EP10-P01'])]))
    t = shots[-1]['t1']
    # D09: Davi unlocks the phone: 14 missed calls, then the Pix, then "Pro senhor?" on him
    a = t + 0.5; c1 = a + 2.0; c2 = a + 4.35
    shots.append(dict(t0=t, t1=c1, card=K + 'calls_ep10.png', trans='dissolve'))
    shots.append(dict(t0=c1, t1=c2, card=K + 'pix_ep10.png', trans=None))
    audio.append((A + 'EP10-D09.wav', a, 0, None, 1.0))
    d7 = D(7); z = 2.6
    shots.append(dict(t0=c2, t1=a + L['EP10-D09'] + 0.08, set=ST, cam=(hx_face(d7), frame_y(d7, z), z), trans=None, snap=(0.05, 1.08),
                      chars=[d7], talk=[(d7, 'EP10-D09', a, 0, L['EP10-D09'])]))
    t = shots[-1]['t1']
    t = say(N(2), 'EP10-N05', t)
    t = say(D(5), 'EP10-D10', t)
    t = say(N(2), 'EP10-N06', t)
    t = say(D(4), 'EP10-D11', t)
    t = say(N(3), 'EP10-N07', t)
    t = say(D(5), 'EP10-D12', t)
    # Paçoca to the viewer: secret lean, then on "Eu?" the bread drawing on the cardboard; hold, soft fade
    a = t + 0.2; eu = a + 6.3; end = a + L['EP10-P02']
    shots.append(dict(t0=t, t1=eu, set=ST, cam=PCU, trans='dissolve', push=0.06, chars=[p5s], talk=[line(p5s, 'EP10-P02', a)]))
    bread = Char('pac', 10, 'bread', 600, 975, 230, shadow=(200, 16))
    shots.append(dict(t0=eu, t1=end + 2.0, set=ST, cam=(600, 880, 2.8), trans=None, push=0.04, chars=[bread]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    for sh in shots:
        st = sh.get('set') or ''
        amb = 'public/audio/amb/amb_parking.wav'
        la = dur(amb); d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3, 'highpass=f=250:poles=2,highpass=f=250:poles=2'))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
