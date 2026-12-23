"""Posting nº 22 "A Academia do Davi" (07/01, 2026-12-22). Adults only, 2 bleeps (Cláudia "Puta merda", Davi "porra"),
NO follow closing shot.
Cast (WHOLE Canva drawings, only the mouth moves): Davi in gym clothes 'davi2w' 70 selfie, 71 flex, 72 point down, 73 neck
(MAHegMxcldI → davi_academia_spread.png, poses 0/1 split apart, noses by hand); Cláudia sitting in the yellow flowered dress
'maew' 80 bill, 81 crossed, 82 hand on chest, 83 finger (MAHegNMM8mQ); Paçoca puppet 'pac'; ending = Paçoca lying with a
pastel, TALKING (MAHegNd3u34 → tools/end_mouths.py → talk_pac3f22_pastel_<V>). Cards tools/cards_ep22.py (fatura_ad;
flashback pastelaria_ad = MAHegFekyY0). Set: set_sofa.png. Voices flow aGRw6XkTbzPMSsWhnrJn, tools/split_takes_ep22.py (AD-*).
render: PYTHONPATH=tools python3 tools/scene.py ep22_academia "out/Foi o Pacoca 22 A Academia do Davi v1 raw.mp4" """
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


CUT_P01 = 8.35   # "e atravessa!" in AD-P01


def scene():
    CX, DX, PX = 260, 690, 470
    SOFA = S + 'set_sofa.png'
    DE = {70: 'smug', 71: 'smug', 72: 'innocent', 73: 'worried'}
    CE = {80: 'angry', 81: 'suspicious', 82: 'scared', 83: 'angry'}
    D = lambda p, x=DX: W('davi2w', p, DE[p], x, 1640, 900, 72, DE[72], shadow=(250, 24))
    C = lambda p, x=CX: W('maew', p, CE[p], x, 1500, 800, 81, CE[81], shadow=(250, 24))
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

    keys = ['AD-D%02d' % i for i in range(1, 10)] + ['AD-C%02d' % i for i in range(1, 10)] + ['AD-P01', 'AD-P02']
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

    def say_then_card(ch, key, t, cut_after, name, z=1.75, gap=0.06, tail=0.4):   # cut to a close-up mid-line
        a = t + gap; cut = a + cut_after
        shots.append(dict(t0=t, t1=cut, set=SOFA, cam=(hx_face(ch), frame_y(ch, z), z), trans='dissolve', chars=[ch],
                          talk=[line(ch, key, a)]))
        shots.append(dict(t0=cut, t1=a + L[key] + tail, card=K + name, trans='cut', push=0.06))
        return shots[-1]['t1']

    # Davi walks in mid-selfie (slow push, no snap); shutter click on the selfie
    # on "Olha o shape, mãe!" (1.55 s into D01) cut to the post he just made: him eating a pastel under the PASTEL sign
    a = 0.1; cut = a + 1.55
    d0 = D(70)
    shots.append(dict(t0=0.0, t1=cut, set=SOFA, cam=(hx_face(d0), frame_y(d0, 1.5), 1.5), trans=None, push=0.16, chars=[d0],
                      talk=[line(d0, 'AD-D01', a)]))
    shots.append(dict(t0=cut, t1=a + L['AD-D01'] + 0.6, card=K + 'selfie_ad.png', trans='cut', push=0.06))
    audio.append((X + 'sfx_shutter.wav', 1.25, 0, None, 0.5))
    t = shots[-1]['t1']
    t = say(C(81), 'AD-C01', t)
    t = say(D(71), 'AD-D02', t)
    t = say(C(83), 'AD-C02', t)
    t = say(D(71), 'AD-D03', t)
    t = say(C(81), 'AD-C03', t)
    # she reads the bill: "Puta merda!" on her, then the bill close-up for "Trezentos e doze reais de pastel"
    audio.append((X + 'sfx_paper.wav', t + 0.05, 0, None, 0.4))
    t = say_then_card(C(80), 'AD-C04', t + 0.15, 1.3, 'fatura_ad.png')
    # D04 "Foi o Paçoca!": ONE pulled-back shot, Davi pointing DOWN, finger short of Paçoca on the floor (Cláudia out of frame)
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Dp = D(72, 600); Dp = D(72, 600 + (edge(Pr, +1) + 15 - edge(Dp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Dp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['AD-D04'] + 0.5, set=SOFA, cam=(cxb, min(Dp.y + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Dp], talk=[line(Dp, 'AD-D04', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession; on "e atravessa!" cut to Davi at the pastelaria across from the gym
    a = t + 0.2; cut = a + CUT_P01
    pu = P(5, 'unimpressed'); MED = (hx(pu), pu.y - pu.h * 0.58, 2.0); PCU = (hx(pu), pu.y - pu.h * 0.66, 2.6)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'AD-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['AD-P01'] + 0.5, card=K + 'pastelaria_ad.png', trans='cut', push=0.06))
    audio.append((X + 'sfx_crunch.wav', cut + 0.3, 0, None, 0.35))
    t = shots[-1]['t1']
    t = say(D(71), 'AD-D05', t)
    t = say(C(81), 'AD-C05', t)
    t = say(D(70), 'AD-D06', t)
    t = say(C(83), 'AD-C06', t)
    t = say(D(70), 'AD-D07', t)
    t = say(C(82), 'AD-C07', t, gap=0.45)
    t = say(D(71), 'AD-D08', t)
    t = say(C(82), 'AD-C08', t, gap=0.45)
    t = say(C(81), 'AD-C09', t, gap=0.3)
    t = say(D(73), 'AD-D09', t)
    # Paçoca: a beat on him, smug, then cut on "Eu?" to him lying with the pastel, talking, held 2 s
    p6 = P(6, 'smug')
    shots.append(dict(t0=t, t1=t + 0.7, set=SOFA, cam=PCU, trans='dissolve', push=0.05, chars=[p6]))
    t += 0.7; a = t + 0.05
    pc = Char('pac', 22, 'pastel', 472, 1680, 1680)
    audio.append((A + 'AD-P02.wav', a, 0, None, 1.0))
    shots.append(dict(t0=t, t1=a + L['AD-P02'] + 2.0, set=SOFA, cam=(472, 990, 1.25), trans='cut', push=0.05, chars=[pc],
                      talk=[(pc, 'AD-P02', a, 0.0, L['AD-P02'])]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_living.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
