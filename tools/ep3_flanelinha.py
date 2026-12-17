"""Ep. 3 "O Flanelinha" (2026-12-17). Format v6: adults only, 61+ s, 2 bleeped swears (Marcão "porra", "cu"),
no cards / audience / name tags, faint logo, soft ending. Whoever talks is centred (z 2.15); the blame is one
pulled-back shot with Marcão and Paçoca, the finger stopping short; Paçoca framed close (2.0 -> 2.6).
Cast (all WHOLE Canva drawings, only the mouth moves; tools/whole_puppet.py):
  Jurandir 'jurandirw' 0 beckon flanela, 1 "tô de olho", 2 palm out, 3 wave bye  (MAHd_USCWJw)
                       4 shrug, 5 arms crossed, 6 thumbs up + R$10, 7 thumb back  (MAHd_T2S2Ys)
  Marcão   'marcaow'  10 arms crossed, 11 hand on chest, 12 dismissive wave, 13 paying R$10  (MAHd_aF9bm0)
                      14 ticket (MULTA R$ 293,47, patched in code), 15 furious, 16 pointing left (MAHd_SzyiVk, tipsy)
  Paçoca   'pac' sitting poses; 'pacpee' 0 = lifting his leg (MAHd_SLZtDc, tools/key_static.py)
Sets: set_street (day, MAHd_GIUT3E), set_street_dusk (tow truck hooked to the car, MAHd_X9WbA0).
Voices: flow girkEpnEXMilKv9HkC1u, cut by tools/split_takes_ep3.py.
render: python3 tools/scene.py ep3_flanelinha "out/Foi o Pacoca Ep3 O Flanelinha.mp4" """
import subprocess
from scene import Char, fit, img
import numpy as np

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'; X = 'public/audio/sfx/'
DAY, DUSK = S + 'set_street.png', S + 'set_street_dusk.png'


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
    """a whole drawing at the scale of its Canva sheet (all poses on one sheet share a scale: `ref` pose is H tall),
    with its FEET centred on x"""
    k = (c, pose, e, x, y, H, ref)
    if k not in _wc:
        sc = H / _box(c, ref, ref_e)[0]; hp, cx, fx = _box(c, pose, e)
        _wc[k] = Char(c, pose, e, x - (fx - cx) * sc, y, hp * sc, **kw)
    return _wc[k]


def scene():
    FEET = 1420
    JX, MX, PX = 690, 360, 120          # Jurandir right, Marcão middle-left, Paçoca far left (no overlaps)
    JE = {0: 'happy', 1: 'smug', 2: 'sly', 3: 'happy', 4: 'innocent', 5: 'smug', 6: 'happy', 7: 'matter'}
    ME = {10: 'angry', 11: 'indignant', 12: 'smug', 13: 'sulk', 14: 'shocked', 15: 'angry', 16: 'shocked'}
    def J(p, x=JX):
        ref, re = (1, 'smug') if p < 4 else (5, 'smug')
        return W('jurandirw', p, JE[p], x, FEET, 820, ref, re, shadow=(230, 22))
    def M(p, x=MX):
        ref, re = (10, 'angry') if p < 14 else (15, 'angry')
        return W('marcaow', p, ME[p], x, FEET, 760, ref, re, shadow=(260, 24))
    P = lambda pose, e, x=PX: fit('pac', pose, e, x, FEET, 300, 0, shadow=(200, 22), blink='blink')
    PC = lambda pose, e: fit('pac', pose, e, 330, 1330, 370, 0, shadow=(240, 26), blink='blink')   # his close-ups

    def hx(ch):                                       # world x of the HEAD (centre of the top 30% of the figure)
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        xs = np.nonzero(a[y0:y0 + int(0.3 * (y1 - y0))].any(0))[0]
        return ch.x + ((xs.min() + xs.max()) / 2 - (x0 + x1) / 2) * sc

    def hx_face(ch):                                  # Jurandir/Marcão with a raised arm: the face, not the arm
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        row = y0 + int(0.12 * (y1 - y0)) if ch.c != 'jurandirw' else y0 + int(0.2 * (y1 - y0))
        xs = np.nonzero(a[row])[0]; runs = np.split(xs, np.nonzero(np.diff(xs) > 2)[0] + 1); r = max(runs, key=len)
        return ch.x + (r.mean() - (x0 + x1) / 2) * sc

    def htop(ch, x=None):                             # world y of the top of the head (cap / hair) above the face
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        x = hx_face(ch) if x is None else x; col = int(round((x - ch.x) / sc + (x0 + x1) / 2))
        ys = np.nonzero(a[y0:y1, max(x0, col - 3):col + 4].any(1))[0]
        return ch.y - ch.h + ys.min() * sc

    def frame_y(ch, z, x=None):                       # head top ~20% below the frame top (view height 1678/z),
        return min(htop(ch, x) + 1678 / z * 0.30, 1680 - 839 / z)    # never below the bottom of the set

    def edge(ch, side):
        x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0); return ch.x + ((x0 if side < 0 else x1) - (x0 + x1) / 2) * sc

    keys = ['EP3-J%02d' % i for i in range(1, 9)] + ['EP3-M%02d' % i for i in range(1, 9)] + ['EP3-P01', 'EP3-P02']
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
            ch = Char(ch.c, ch.pose, ch.expr, ch.x + dx, ch.y, ch.h, shadow=ch.shadow, blink=ch.blink); x += dx
        shots.append(dict(t0=t, t1=a + L[key] + tail, set=st, cam=(x, frame_y(ch, z, x), z), trans=kw.pop('trans', 'dissolve'),
                          chars=[ch], talk=[line(ch, key, a)], **kw))
        return shots[-1]['t1']

    WIDE = (472, 840, 1.0)

    # ---- afternoon: Marcão parks in front of the no-parking sign, Jurandir appears with his flanela
    t = say(J(0), 'EP3-J01', 0.0, DAY, gap=0.05, trans=None, z=1.75)   # wide enough for the waving flanela
    t = say(M(10), 'EP3-M01', t)
    t = say(J(1), 'EP3-J02', t)
    t = say(M(11), 'EP3-M02', t)
    t = say(J(2), 'EP3-J03', t)
    t = say(M(12), 'EP3-M03', t)
    t = say(J(3), 'EP3-J04', t)
    # wide: the three of them, Marcão heading for the bar (silent)
    # v3 (user: they look and wave in different directions; "they should be walking in opposite directions"): Marcão
    # (mirrored, facing the bar) walks off left with Paçoca, Jurandir walks off right, waving back at him
    Mw = W('marcaow', 12, 'smug', 470, FEET, 760, 10, 'angry', shadow=(260, 24), flip=True)
    shots.append(dict(t0=t, t1=t + 1.6, set=DAY, cam=WIDE, trans='dissolve', push=0.03,
                      chars=[fit('pac', 3, 'neutral', 170, FEET, 300, 0, shadow=(200, 22), flip=True), Mw, J(3, 770)], walk={0: -150, 1: -150, 2: 110}))
    t += 1.6
    # ---- dusk, some beers later: the ticket on the windscreen; the tow truck is already hooked up behind them
    audio.append((X + 'sfx_paper.wav', t + 0.3, 0, None, 0.6))
    shots.append(dict(t0=t, t1=t + 1.6, set=DUSK, cam=WIDE, trans='dissolve', push=0.04,
                      chars=[P(0, 'neutral'), M(14), J(5)]))
    t += 1.6
    t = say(M(14), 'EP3-M04', t, DUSK, snap=(0.06 + 1.6, 1.1))
    t = say(J(4), 'EP3-J05', t, DUSK)
    t = say(M(15), 'EP3-M05', t, DUSK)
    t = say(J(5), 'EP3-J06', t, DUSK)
    # M06: "Então quem me fez parar na frente da placa?" close on Marcão; "Foi o Paçoca!" = ONE pulled-back shot with
    # both, his finger stopping short of Paçoca; "Ele parou pra fazer xixi..." = the flashback at the sign (day set)
    a = t + 0.06; blame = a + 2.25; flash = a + 3.40; end = a + L['EP3-M06'] + 0.3   # v3: M06's inner pause trimmed
    m15 = M(15)
    shots.append(dict(t0=t, t1=blame, set=DUSK, cam=(hx_face(m15), frame_y(m15, 2.15), 2.15), trans='dissolve',
                      chars=[m15], talk=[line(m15, 'EP3-M06', a)]))
    Pb = P(0, 'unimpressed', 215)
    # v3 (user: "points up instead of down at Paçoca"): Canva MAHd_-iOAsw, pointing DOWN at him (pose 17), same height as pose 16
    H16 = M(16).h
    Md = lambda x: W('marcaow', 17, 'shocked', x, FEET, H16, 17, 'shocked', shadow=(260, 24))
    Mp = Md(600); Mp = Md(600 + (edge(Pb, +1) + 18 - edge(Mp, -1)))
    zb = 1.15; cxb = min(max((hx(Pb) + hx_face(Mp)) / 2, 540 / zb), 944 - 540 / zb)
    shots.append(dict(t0=blame, t1=flash, set=DUSK, cam=(cxb, min(FEET + 60 - 839 / zb, 1680 - 839 / zb), zb), trans=None, push=0.03,
                      chars=[Pb, Mp], talk=[(Mp, 'EP3-M06', a, 0, L['EP3-M06'])]))
    pee = Char('pacpee', 0, 'pee', 690, 985, 250, flip=True, shadow=(150, 14))
    shots.append(dict(t0=flash, t1=end, set=DAY, cam=(640, 800, 1.6), trans='dissolve', push=0.05, chars=[pee]))
    t = end
    # Paçoca's confession, close and centred, gliding in
    a = t + 0.2; split = a + 2.55
    p5 = PC(5, 'smug'); MED = (hx(p5), frame_y(p5, 2.0, hx(p5)), 2.0); PCU = (hx(p5), frame_y(p5, 2.6, hx(p5)), 2.6)
    shots.append(dict(t0=t, t1=split, set=DUSK, cam=MED, trans='dissolve', push=0.05, chars=[PC(5, 'unimpressed')],
                      talk=[line(PC(5, 'unimpressed'), 'EP3-P01', a)]))
    shots.append(dict(t0=split, t1=a + L['EP3-P01'] + 0.3, set=DUSK, cam=PCU, trans='glide', glide_from=MED, push=0.04,
                      chars=[PC(5, 'smug')], talk=[(PC(5, 'smug'), 'EP3-P01', a, 0, L['EP3-P01'])]))
    t = shots[-1]['t1']
    t = say(M(13), 'EP3-M07', t, DUSK)
    t = say(J(6), 'EP3-J07', t, DUSK)
    # the tow truck starts up: wide, everyone sees it
    audio.append((X + 'sfx_truckleave.wav', t - 0.35, 0, None, 0.8))   # v3: starts under J07's tail (user: long pause)
    shots.append(dict(t0=t, t1=t + 0.9, set=DUSK, cam=(472, 840, 1.0), trans=None, push=0.05,
                      chars=[P(0, 'shocked'), M(15), J(6)]))
    t += 0.9
    t = say(M(15), 'EP3-M08', t, DUSK, snap=(0.06 + 0.9, 1.1))
    t = say(J(7), 'EP3-J08', t, DUSK)
    # Paçoca to the viewer; on "Fiz xixi no pneu do guincho" cut to him at the truck's tyre, back to him to end
    a = t + 0.2; tyre = a + 5.72; back = a + 7.60; end = a + L['EP3-P02']
    shots.append(dict(t0=t, t1=tyre, set=DUSK, cam=PCU, trans='dissolve', push=0.06, chars=[PC(5, 'smug')],
                      talk=[line(PC(5, 'smug'), 'EP3-P02', a)]))
    pee2 = Char('pacpee', 0, 'pee', 790, 988, 205, flip=True, shadow=(140, 12))
    shots.append(dict(t0=tyre, t1=back, set=DUSK, cam=(696, 790, 1.9), trans=None, push=0.04, chars=[pee2]))
    p6 = PC(6, 'smug')
    shots.append(dict(t0=back, t1=end + 1.8, set=DUSK, cam=(hx(p6), frame_y(p6, 2.6, hx(p6)) + 20, 2.6), trans=None, push=0.04,
                      chars=[p6], talk=[(p6, 'EP3-P02', a, 0, L['EP3-P02'])]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_parking.wav'; la = dur(amb)
    for sh in shots:
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3, 'highpass=f=250:poles=2,highpass=f=250:poles=2'))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
