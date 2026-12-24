"""Posting nº 23 "IPTU Chegou" (08/01, 2026-12-24). Adults only, 2 bleeps (Marcão "Puta que pariu", Cláudia "Porra"),
NO follow closing shot.
Cast (WHOLE Canva drawings, only the mouth moves): Marcão in tank top with phone 'marcaow' 90 show, 91 chest, 92 point down,
93 forehead (MAHekpbHhkE → marcao_iptu.png); Cláudia sitting, yellow dress 'maew' 80–83 (nº 22); Paçoca puppet 'pac';
ending = Paçoca on the sofa with a phone, TALKING (MAHekhKZH-s → tools/end_mouths.py → talk_pac3f23_celular_<V>).
Cards tools/cards_ep23.py (boleto_ip, pix_ip, msg_ip; flashback carne_ip = MAHekst7-1Y). Set: set_sofa.png.
Voices flow 2t8mdXG6WckF3yb08nsH, tools/split_takes_ep23.py (IP-*).
render: PYTHONPATH=tools python3 tools/scene.py ep23_iptu "out/Foi o Pacoca 23 IPTU Chegou v1 raw.mp4" """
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


CUT_P01 = 1.70   # "Ele dobrou o carnê" in IP-P01
CUT_M03 = 1.45   # "O brasão!" in IP-M03


def scene():
    CX, MX, PX = 260, 690, 470
    SOFA = S + 'set_sofa.png'
    ME = {90: 'angry', 91: 'smug', 92: 'angry', 93: 'worried'}
    CE = {80: 'angry', 81: 'suspicious', 82: 'scared', 83: 'angry'}
    M = lambda p, x=MX: W('marcaow', p, ME[p], x, 1640, 840, 92, ME[92], shadow=(250, 24))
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

    keys = ['IP-M%02d' % i for i in range(1, 10)] + ['IP-C%02d' % i for i in range(1, 10)] + ['IP-P01', 'IP-P02']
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
    def card(name, t, d, sfx=None):
        shots.append(dict(t0=t, t1=t + d, card=K + name, trans='cut', push=0.06))
        if sfx: audio.append((X + sfx, t + 0.1, 0, None, 0.4))
        return t + d

    # Marcão bursts in waving his phone (slow push, no snap)
    t = say(M(90), 'IP-M01', 0.0, gap=0.1, trans=None, push=0.16, z=1.5)
    t = say(C(81), 'IP-C01', t)
    t = say(M(90), 'IP-M02', t)
    t = say(C(81), 'IP-C02', t)
    # M03 "Tem até foto de perfil. O brasão!" → the fake bill on his phone; Cláudia reads it over the card (C03)
    a = t + 0.06; cut = a + CUT_M03; m = M(91)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=(hx_face(m), frame_y(m, 1.75), 1.75), trans='dissolve', chars=[m],
                      talk=[line(m, 'IP-M03', a)]))
    c3 = a + L['IP-M03'] + 0.25
    audio.append((A + 'IP-C03.wav', c3, 0, None, 1.0))
    t = card('boleto_ip.png', cut, c3 + L['IP-C03'] + 0.3 - cut, 'sfx_ping.wav')
    t = say(M(91), 'IP-M04', t)
    t = say(C(83), 'IP-C04', t)
    t = card('pix_ip.png', t, 1.9, 'sfx_ping.wav')
    t = say(C(82), 'IP-C05', t)
    t = say(M(91), 'IP-M05', t)
    t = say(C(83), 'IP-C06', t)
    # M06 "Foi o Paçoca!": ONE pulled-back shot, Marcão pointing DOWN, finger short of Paçoca on the floor
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Mp = M(92, 600); Mp = M(92, 600 + (edge(Pr, +1) + 15 - edge(Mp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Mp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['IP-M06'] + 0.5, set=SOFA, cam=(cxb, min(Mp.y + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Mp], talk=[line(Mp, 'IP-M06', a)]))
    t = shots[-1]['t1']
    # Paçoca: on "Ele dobrou o carnê" cut to the flashback of Marcão wedging the carnê under the table leg
    a = t + 0.2; cut = a + CUT_P01
    pu = P(5, 'unimpressed'); MED = (hx(pu), pu.y - pu.h * 0.58, 2.0)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'IP-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['IP-P01'] + 0.5, card=K + 'carne_ip.png', trans='cut', push=0.08))
    t = shots[-1]['t1']
    t = say(C(80), 'IP-C07', t)          # she reads the real carnê
    t = say(M(93), 'IP-M07', t)
    t = say(C(81), 'IP-C08', t)
    t = say(M(90), 'IP-M08', t)
    t = card('msg_ip.png', t, 2.0, 'sfx_ping.wav')
    t = say(M(90), 'IP-M09', t)
    t = say(C(83), 'IP-C09', t, gap=0.15)
    # Paçoca's last line on the drawing of him with the phone on the sofa, talking, held 2 s
    a = t + 0.2
    pc = Char('pac', 23, 'celular', 472, 1680, 1680)
    audio.append((A + 'IP-P02.wav', a, 0, None, 1.0))
    shots.append(dict(t0=t, t1=a + L['IP-P02'] + 2.0, set=SOFA, cam=(472, 960, 1.3), trans='dissolve', push=0.05, chars=[pc],
                      talk=[(pc, 'IP-P02', a, 0.0, L['IP-P02'])]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_living.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
