"""Posting nº 9 "O Uber Cancelou" (old Ep. 7, 2026-12-17). Format v6: adults only, 61+ s, 2 bleeps (Bia "merda",
"puta"), no cards / audience / name tags, faint logo, soft ending. Whoever talks is centred (z 2.15); the blame is one
pulled-back shot with Davi and Paçoca, Davi pointing DOWN, finger stopping short; Paçoca framed close (2.0 -> 2.6).
Cast (WHOLE Canva drawings, only the mouth moves; tools/whole_puppet.py):
  Bia  'bia2w'  0 phone annoyed, 1 phone up + hip angry, 2 shocked, 3 hip side-eye left  (MAHeAstibO4)
                4 sitting furious with phone (back seat)                                   (MAHeBP4vuwU)
  Davi 'davi2w' 0 leash innocent, 1 lean smug, 2 point down innocent, 3 shrug smug        (MAHeAu8qQis)
  Paçoca 'pac' sitting poses (never pose 1)
Sets / scenes: set_street (day); scene_rodrigo_arrives (MAHeBBYYUNE, Rodrigo waving from the silver car);
scene_car_driver (MAHeBLqK-UY, Rodrigo driving, grin in the mirror); set_backseat (MAHeBPStGFk).
Phone close-ups: tools/cards_ep9.py (made-up ride app "VaiJá").
Voices: flow EuAAj01oo9oUZY6jbIHq, cut by tools/split_takes_ep9.py.
render: python3 tools/scene.py ep9_uber "out/Foi o Pacoca 9 O Uber Cancelou v1.mp4" """
import subprocess
from scene import Char, fit, img
import numpy as np

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'; X = 'public/audio/sfx/'
DAY = S + 'set_street.png'; SEAT = S + 'set_backseat.png'
BSEAT = (1150, 1720)    # Bia in the back seat: height, feet y (user v1: 'she looks tiny')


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
    FEET = 1420
    BX, DX, PX = 700, 400, 165          # Bia right, Davi middle-left with the leash, Paçoca at his feet on the left
    BE = {0: 'annoyed', 1: 'angry', 2: 'shocked', 3: 'suspicious'}
    DE = {0: 'innocent', 1: 'smug', 2: 'innocent', 3: 'smug'}
    B = lambda p, x=BX: W('bia2w', p, BE[p], x, FEET, 800, 0, 'annoyed', shadow=(200, 20))
    D = lambda p, x=DX, flip=False: W('davi2w', p, DE[p], x, FEET, 830, 0, 'innocent', shadow=(220, 22), flip=flip)
    P = lambda pose, e, x=PX: fit('pac', pose, e, x, FEET, 300, 0, shadow=(200, 22), blink='blink')
    PC = lambda pose, e: fit('pac', pose, e, 330, 1330, 370, 0, shadow=(240, 26), blink='blink')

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

    keys = ['EP9-B%02d' % i for i in range(1, 12)] + ['EP9-D%02d' % i for i in range(1, 9)] + ['EP9-P01', 'EP9-P02']
    L = {k: dur(A + k + '.wav') for k in keys}
    shots, audio = [], []

    def line(ch, key, at):
        audio.append((A + key + '.wav', at, 0, None, 1.0))
        return (ch, key, at, 0.0, L[key])

    def say(ch, key, t, st=DAY, gap=0.06, tail=0.08, z=2.15, **kw):
        """a speaking shot: close-up CENTRED on the speaker's face"""
        a = t + gap; x = hx_face(ch) if ch.c != 'pac' else hx(ch); m = 540 / z
        if not m <= x <= 944 - m:
            dx = min(max(x, m), 944 - m) - x
            ch = Char(ch.c, ch.pose, ch.expr, ch.x + dx, ch.y, ch.h, flip=ch.flip, shadow=ch.shadow, blink=ch.blink); x += dx
        shots.append(dict(t0=t, t1=a + L[key] + tail, set=st, cam=(x, frame_y(ch, z), z), trans=kw.pop('trans', 'dissolve'),
                          chars=[ch], talk=[line(ch, key, a)], **kw))
        return shots[-1]['t1']

    def card(path, key, t, upto=None, gap=0.06, pre=0.0, sfx=None):
        """a phone close-up; the line (if any) plays over it; `upto` = cut away this far into the line"""
        if sfx: audio.append((X + sfx, t, 0, None, 0.7))
        a = t + pre + gap
        t1 = (a + (upto if upto is not None else L[key]) + 0.08) if key else t + pre
        if key: audio.append((A + key + '.wav', a, 0, None, 1.0))
        shots.append(dict(t0=t, t1=t1, card=path, trans='dissolve'))
        return t1, a

    WIDE = (472, 840, 1.0)

    # ---- the sidewalk: Bia dressed up, staring at her phone (opening: slow zoom in, no snap)
    t = say(B(0), 'EP9-B01', 0.0, gap=0.05, trans=None, push=0.16)
    t = say(D(0), 'EP9-D01', t)
    t = say(B(0), 'EP9-B02', t)
    t = say(D(3), 'EP9-D02', t)
    t = say(B(3), 'EP9-B03', t)
    # wide, silent: the three of them, Paçoca at Davi's feet on the leash
    shots.append(dict(t0=t, t1=t + 1.2, set=DAY, cam=WIDE, trans='dissolve', push=0.03, chars=[P(0, 'neutral'), D(0), B(0)]))
    t += 1.2
    t = say(D(0), 'EP9-D03', t)
    t = say(B(1), 'EP9-B04', t)
    t = say(D(3), 'EP9-D04', t)
    t = say(B(1), 'EP9-B05', t, snap=(0.06 + 1.95, 1.1))
    # buzz: the cancelled ride; she reads it out over the close-up
    t, _ = card(K + 'cancel_ep9.png', 'EP9-B06', t, pre=0.45, sfx='sfx_ping.wav')
    # D05: "Quatro vírgula dois, Bia?" over her rating, then Davi leaning in, smug
    a = t + 0.06; cut = a + 1.55
    shots.append(dict(t0=t, t1=cut, card=K + 'rating_ep9.png', trans='dissolve'))
    audio.append((A + 'EP9-D05.wav', a, 0, None, 1.0))
    d1 = D(1, 430)                                  # leaning in (not mirrored: the 10 on his jersey would read 01)
    x = hx_face(d1); z = 2.15
    shots.append(dict(t0=cut, t1=a + L['EP9-D05'] + 0.08, set=DAY, cam=(x, frame_y(d1, z), z), trans=None, chars=[d1],
                      talk=[(d1, 'EP9-D05', a, 0, L['EP9-D05'])]))
    t = shots[-1]['t1']
    t = say(B(1), 'EP9-B07', t)
    # D06 "Foi o Paçoca!": ONE pulled-back shot with both, Davi pointing DOWN, the finger stopping short of Paçoca
    Pb = P(0, 'unimpressed', 210)
    Dp = D(2, 520); Dp = D(2, 520 + (edge(Pb, +1) + 18 - edge(Dp, -1)))
    zb = 1.2; cxb = min(max((hx(Pb) + hx_face(Dp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['EP9-D06'] + 0.35, set=DAY, cam=(cxb, min(FEET + 60 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.03, chars=[Pb, Dp], talk=[line(Dp, 'EP9-D06', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession, close and centred, gliding in
    a = t + 0.2; split = a + 4.4
    p5 = PC(5, 'unimpressed'); p5s = PC(5, 'smug')
    MED = (hx(p5), frame_y(p5, 2.0), 2.0); PCU = (hx(p5s), frame_y(p5s, 2.6), 2.6)
    shots.append(dict(t0=t, t1=split, set=DAY, cam=MED, trans='dissolve', push=0.05, chars=[p5], talk=[line(p5, 'EP9-P01', a)]))
    shots.append(dict(t0=split, t1=a + L['EP9-P01'] + 0.3, set=DAY, cam=PCU, trans='glide', glide_from=MED, push=0.04,
                      chars=[p5s], talk=[(p5s, 'EP9-P01', a, 0, L['EP9-P01'])]))
    t = shots[-1]['t1']
    # B08: buzz, "Aceitou! Rodrigo, carro prata..." over the app, then "Rodrigo?!" on Bia, shocked
    t0 = t; audio.append((X + 'sfx_ping.wav', t, 0, None, 0.7)); a = t + 0.45; cut = a + 2.85
    shots.append(dict(t0=t0, t1=cut, card=K + 'accepted_ep9.png', trans='dissolve'))
    audio.append((A + 'EP9-B08.wav', a, 0, None, 1.0))
    b2 = B(2); z = 2.15
    shots.append(dict(t0=cut, t1=a + L['EP9-B08'] + 0.08, set=DAY, cam=(hx_face(b2), frame_y(b2, z), z), trans=None,
                      snap=(0.05, 1.1), chars=[b2], talk=[(b2, 'EP9-B08', a, 0, L['EP9-B08'])]))
    t = shots[-1]['t1']
    t = say(D(3), 'EP9-D07', t)
    t = say(B(2), 'EP9-B09', t)
    t = say(D(1, 430), 'EP9-D08', t)
    # the silver car pulls up: Rodrigo grinning and waving through the window (drawn scene, no puppets)
    shots.append(dict(t0=t, t1=t + 2.0, set=S + 'scene_rodrigo_arrives.png', cam=(500, 680, 1.12), trans='dissolve', push=0.05, chars=[]))
    t += 2.0
    t = say(B(3), 'EP9-B10', t)
    audio.append((X + 'sfx_cardoor.wav', t - 0.1, 0, None, 0.7))
    # in the car: Rodrigo grinning in the mirror, the surge price, and Bia in the back seat
    shots.append(dict(t0=t, t1=t + 1.4, set=S + 'scene_car_driver.png', cam=(472, 700, 1.25), trans='dissolve', push=0.05, chars=[]))
    t += 1.4
    t, _ = card(K + 'tarifa_ep9.png', None, t, pre=1.1)
    bs = W('bia2w', 4, 'angry', 472, BSEAT[1], BSEAT[0], 4, 'angry')   # sitting ON the cushion (seat top ~y 1120)
    t = say(bs, 'EP9-B11', t, st=SEAT, z=1.6, snap=(0.06 + 0.75, 1.08))   # pulled back a bit: the seat stays in view
    # Paçoca to the viewer: secret lean, then paws crossed on "Eu?"; hold, soft fade
    a = t + 0.2; eu = a + 6.05; end = a + L['EP9-P02']
    shots.append(dict(t0=t, t1=eu, set=DAY, cam=PCU, trans='dissolve', push=0.06, chars=[p5s],
                      talk=[line(p5s, 'EP9-P02', a)]))
    p6 = PC(6, 'smug')
    shots.append(dict(t0=eu, t1=end + 2.2, set=DAY, cam=(hx(p6), frame_y(p6, 2.6) + 20, 2.6), trans=None, push=0.04,
                      chars=[p6], talk=[(p6, 'EP9-P02', a, 0, L['EP9-P02'])]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    for sh in shots:
        st = sh.get('set') or ''
        amb = 'public/audio/amb/amb_car.wav' if ('car_driver' in st or 'backseat' in st) else 'public/audio/amb/amb_parking.wav'
        la = dur(amb); d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3, 'highpass=f=250:poles=2,highpass=f=250:poles=2'))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
