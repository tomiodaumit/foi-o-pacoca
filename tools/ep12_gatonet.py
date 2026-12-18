"""Posting nº 12 "Gatonet" (backlog idea, 2026-12-18). Format v6: adults only, 61+ s, 2 bleeps (Marcão "porra",
"Caralho"), faint logo, soft ending (the follow closing shot is added after the render by tools/cta_overlay.py).
Whoever talks is centred; the blame is ONE pulled-back shot (Marcão standing, pointing DOWN, finger short of Paçoca).
Cast (WHOLE Canva drawings, only the mouth moves; tools/whole_puppet.py):
  Tio Jorge 'jorgew' 0 holding the box, 1 "psst", 2 shrug, 3 leaving + wave (MAHeGyR6n4w)
  Marcão 'marcaow' 0–3 sitting with the remote (Ep. 11, MAHd7-PtV-k) · 20 sitting, hands on head, 21 sitting,
         shaking the remote, 22 standing, pointing down, 23 standing, hands on cheeks (MAHeG3MJRlw)
  Paçoca puppet 'pac' on the middle cushion; ending drawing: blanket + remote + popcorn (MAHeGzq1Iis, key_static →
         talk_pac3f11_blanket_X)
Set: set_sofa.png. TV close-ups tools/cards_ep12.py (live / frozen "CARREGANDO…" / PLANTÃO news).
Voices: flow cHIgIcSYsdWRpYtPPbWh, cut by tools/split_takes_ep12.py (keys P12-*).
render: PYTHONPATH=tools python3 tools/scene.py ep12_gatonet "out/Foi o Pacoca 12 Gatonet v1.mp4" """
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
    HM = 800 * _box('marcaow', 0, 'neutral')[0] / _box('marcaow', 0, 'neutral')[0]   # Marcão sitting with the remote, as tall as in Ep. 11
    MX, JX, PX = 740, 340, 470          # Jorge never shares a frame with Paçoca; x 340 keeps the box he holds inside the set
    ME = {0: 'neutral', 1: 'look_left', 2: 'smug', 3: 'worried', 20: 'shocked', 21: 'angry', 22: 'angry', 23: 'shocked'}
    JE = {0: 'smug', 1: 'sly', 2: 'innocent', 3: 'worried'}

    def M(p, x=MX, y=1500):
        if p < 20:
            return Char('marcaow', p, ME[p], x, 1500, HM, shadow=(250, 22))
        if p in (20, 21):                                           # new sheet, sitting: same height as his old sitting
            return W('marcaow', p, ME[p], x, 1500, HM, 20, 'shocked', shadow=(250, 22))
        return W('marcaow', p, ME[p], x, y, HM * 1.15, 23, 'shocked', shadow=(250, 24))   # standing, like Ep. 11's
    J = lambda p, x=JX: W('jorgew', p, JE[p], x, 1640, HM * 1.12, 2, 'innocent', shadow=(240, 24))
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

    keys = ['P12-J%02d' % i for i in range(1, 6)] + ['P12-M%02d' % i for i in range(1, 10)] + ['P12-P01', 'P12-P02']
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

    WIDE = (472, 1080, 1.15)
    # ---- Jorge arrives with the box (opening: slow zoom in on him, no snap)
    t = say(J(0), 'P12-J01', 0.0, gap=0.05, trans=None, push=0.16, z=1.6, dx=-90)   # wider, a little left: the box in his hand shows
    t = say(M(0), 'P12-M01', t)
    t = say(J(1), 'P12-J02', t)
    t = say(M(3), 'P12-M02', t)
    t = say(J(0), 'P12-J03', t)
    t = say(M(2), 'P12-M03', t)
    # the final on the pirate box, then it freezes on the penalty
    t0 = t; t = card('tv_ep12_live.png', t, 1.5)
    audio.append((X + 'sfx_whistle.wav', t0 + 0.3, 0, None, 0.35))
    t = card('tv_ep12_load.png', t, 1.2, trans='cut')
    t = say(M(20), 'P12-M04', t, snap=(0.1, 1.1))
    t = say(J(2), 'P12-J04', t)
    t = say(M(21), 'P12-M05', t)
    # the picture comes back… on the news
    t0 = t; t = card('tv_ep12_news.png', t, 2.0, trans='cut')
    audio.append(('public/audio/plateia/sting.wav', t0 + 0.05, 0, None, 0.5))
    # Jorge's exit (user v2: "I don't like the way tio Jorge walks out, create a scene in Canva"): "Ih… derrubaram o
    # servidor." on his close-up, then on "Vou ali comprar pão" (2.38 s into the line) cut to the drawn scene of him
    # walking out of the front door from behind, box under his arm, waving, a busy Rio street outside (Canva MAHeHqMnEYA → cards/exit_ep12.png; the US-looking street MAHeHtiM_tE is _v1)
    j2 = J(2); a = t + 0.06; cut = a + 2.3
    z = 2.15; x = min(max(hx_face(j2), 540 / z), 944 - 540 / z)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=(x, frame_y(j2, z), z), trans='dissolve', chars=[j2], talk=[line(j2, 'P12-J05', a)]))
    shots.append(dict(t0=cut, t1=a + L['P12-J05'] + 0.6, card=K + 'exit_ep12.png', trans='cut', push=0.06))
    audio.append((X + 'sfx_door.wav', a + L['P12-J05'] + 0.1, 0, None, 0.4))
    t = shots[-1]['t1']
    t = say(M(21), 'P12-M06', t)
    t = say(M(1), 'P12-M07', t)
    # M08 "Foi o Paçoca!": ONE pulled-back shot, Marcão standing and pointing DOWN, finger short of Paçoca on the sofa
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')   # on the floor: the point goes DOWN to him
    Mf = M(22, 690, 1640); Mf = M(22, 690 + (edge(Pr, +1) + 15 - edge(Mf, -1)), 1640)
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Mf)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['P12-M08'] + 0.5, set=SOFA, cam=(cxb, min(Mf.y + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Mf], talk=[line(Mf, 'P12-M08', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession, close and centred, gliding in
    a = t + 0.2; split = a + 3.2
    pu, ps = P(5, 'unimpressed'), P(5, 'smug')
    MED = (hx(ps), ps.y - ps.h * 0.58, 2.0); PCU = (hx(ps), ps.y - ps.h * 0.66, 2.6)
    shots.append(dict(t0=t, t1=split, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'P12-P01', a)]))
    shots.append(dict(t0=split, t1=a + L['P12-P01'] + 0.25, set=SOFA, cam=PCU, trans='glide', glide_from=MED, push=0.04,
                      chars=[ps], talk=[(ps, 'P12-P01', a, 0, L['P12-P01'])]))
    t = shots[-1]['t1']
    t = say(M(23, 560, 1640), 'P12-M09', t, snap=(0.1, 1.1))
    # Paçoca to the viewer; on "Eu?" cut to him in the blanket with the remote and popcorn, held
    a = t + 0.2; eu = a + 3.68
    p6 = P(6, 'smug')
    shots.append(dict(t0=t, t1=eu, set=SOFA, cam=PCU, trans='dissolve', push=0.05, chars=[p6], talk=[line(p6, 'P12-P02', a)]))
    bl = Char('pac', 11, 'blanket', PX, 1300, 470)          # a held drawing (its mouth is drawn): no lip sync
    shots.append(dict(t0=eu, t1=a + L['P12-P02'] + 2.0, set=SOFA, cam=(PX, 1300 - 235, 2.0), trans='cut', push=0.05,
                      chars=[bl]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_living.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.35))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
