"""Posting nº 13 "Bolão" (backlog idea, 2026-12-19). Format v6: adults only, 61+ s, 2 bleeps (Cláudia "Puta que pariu",
"merda"), faint logo, soft ending, NO follow closing shot (user 2026-12-18).
Whoever talks is centred; the blame is ONE pulled-back shot (Davi standing, pointing DOWN, finger short of Paçoca).
Cast (WHOLE Canva drawings, only the mouth moves; tools/whole_puppet.py):
  Cláudia 'maew' 20 sitting with the bolão list, 21 standing pointing at the TV, 22 standing hand out, 23 standing
          fists clenched (MAHeMb0GkH8, red dress)
  Davi 'davi2w' 10 patting his pocket, 11 fists up, 12 nervous rubbing his neck, 13 pointing down (MAHeMW60cyw)
  Paçoca puppet 'pac' on the middle cushion / on the floor for the blame; ending drawing: party hat + bib
          (MAHeMatlB10, key_static → talk_pac3f12_party_X)
Set: set_sofa.png. Close-ups tools/cards_ep13.py (tv_ep13_draw "SORTEIO DA VIRADA" 04 11 19 23 37 52, bet_ep13 BetZão).
Voices: flow N2OGG1SWqpRnPK71DO8R, cut by tools/split_takes_ep13.py (keys P13-*).
render: PYTHONPATH=tools python3 tools/scene.py ep13_bolao "out/Foi o Pacoca 13 Bolao v1.mp4" """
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
    CX, DX, PX = 250, 690, 470          # Cláudia left, Davi right, Paçoca on the middle cushion
    CE = {20: 'suspicious', 21: 'excited', 22: 'angry', 23: 'angry'}
    DE = {10: 'smug', 11: 'happy', 12: 'nervous', 13: 'innocent'}
    C = lambda p, x=CX: (W('maew', 20, CE[20], x, 1500, 800, 20, CE[20], shadow=(250, 22)) if p == 20
                         else W('maew', p, CE[p], x, 1640, 900, 23, CE[23], shadow=(250, 24)))
    D = lambda p, x=DX: W('davi2w', p, DE[p], x, 1640, 940, 12, DE[12], shadow=(250, 24))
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

    keys = ['P13-C%02d' % i for i in range(1, 9)] + ['P13-D%02d' % i for i in range(1, 8)] + ['P13-P01', 'P13-P02']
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

    # ---- the list, the ticket, the numbers
    t = say(C(20), 'P13-C01', 0.0, gap=0.05, trans=None, push=0.16)
    t = say(D(10), 'P13-D01', t)
    t = say(C(20), 'P13-C02', t)
    t = say(D(10), 'P13-D02', t)
    t = say(C(20), 'P13-C03', t)
    t = say(D(12), 'P13-D03', t)
    t0 = t; t = card('tv_ep13_draw.png', t, 2.2)
    audio.append(('public/audio/plateia/sting.wav', t0 + 0.1, 0, None, 0.45))
    t = say(C(21), 'P13-C04', t, snap=(0.1, 1.1))
    t = say(D(11), 'P13-D04', t)
    t = say(C(22), 'P13-C05', t)
    t = say(D(12), 'P13-D05', t)
    t = say(C(22), 'P13-C06', t)
    # D06 "Foi o Paçoca! Ele comeu!": ONE pulled-back shot, Davi pointing DOWN, finger short of Paçoca on the floor
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Dp = D(13, 690); Dp = D(13, 690 + (edge(Pr, +1) + 15 - edge(Dp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Dp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['P13-D06'] + 0.5, set=SOFA, cam=(cxb, min(Dp.y + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Dp], talk=[line(Dp, 'P13-D06', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession, close; on "Ele apostou…" cut to the BetZão history on Davi's phone
    a = t + 0.2; cut = a + 3.45
    pu, ps = P(5, 'unimpressed'), P(5, 'smug')
    MED = (hx(ps), ps.y - ps.h * 0.58, 2.0); PCU = (hx(ps), ps.y - ps.h * 0.66, 2.6)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'P13-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['P13-P01'] + 0.5, card=K + 'bet_ep13.png', trans='cut'))
    t = shots[-1]['t1']
    t = say(C(23), 'P13-C07', t, snap=(0.1, 1.1))
    t = say(D(12), 'P13-D07', t)
    t = say(C(23), 'P13-C08', t)
    # Paçoca to the viewer; on "Eu?" (4.54 s into P02) cut to him in the party hat and bib, held
    a = t + 0.2; eu = a + 4.5
    p6 = P(6, 'smug')
    shots.append(dict(t0=t, t1=eu, set=SOFA, cam=PCU, trans='dissolve', push=0.05, chars=[p6], talk=[line(p6, 'P13-P02', a)]))
    pa = Char('pac', 12, 'party', PX, 1500, 520)            # a held drawing (its mouth is drawn): no lip sync
    shots.append(dict(t0=eu, t1=a + L['P13-P02'] + 2.0, set=SOFA, cam=(PX, 1500 - 260, 2.0), trans='cut', push=0.05, chars=[pa]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_living.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.35))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
