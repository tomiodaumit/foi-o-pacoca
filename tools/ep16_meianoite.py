"""Posting nº 16 "Mensagem da Meia-Noite" (01/01, 2026-12-21; replaces the set-aside "Pote de Sorvete"). Adults only,
2 bleeps (Bia "Puta que pariu", Davi "Caralho"), NO follow closing shot.
Cast (WHOLE Canva drawings, only the mouth moves): Bia 'bia2w' 10 looking at phone (phone covers her chin: silent only),
11 showing the phone, 12 pointing down, 13 hands on cheeks (white party dress, smudged mascara, MAHeXQKAXSU); Davi 'davi2w'
20–23 hungover in white (reused from Pote de Sorvete); Paçoca puppet 'pac'; ending drawing Paçoca in his bed with a sleep
mask + "NÃO PERTURBE" (MAHeXSR3M8s → talk_pac3f17_cama_X); cards tools/cards_ep16m.py (msg_mm, apagar_mm, digitando_mm,
quem_mm) + midnight selfie flashback (MAHeXY7KwSM → cards/selfie_mm.png). Set: set_sofa_xmas.png.
Voices flow seCPQ8pdxS120wAKIBPA, tools/split_takes_ep16m.py (MM-*).
render: PYTHONPATH=tools python3 tools/scene.py ep16_meianoite "out/Foi o Pacoca 16 Mensagem da Meia-Noite v1 raw.mp4" """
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


def scene():
    BX, DX, PX = 250, 690, 470          # Bia sitting on the left cushion, Davi standing right, Paçoca on the middle cushion
    SOFA = S + 'set_sofa_xmas.png'
    BE = {10: 'shocked', 11: 'shocked', 12: 'angry', 13: 'shocked', 20: 'shocked', 21: 'angry', 22: 'shocked', 23: 'shocked'}
    DE = {20: 'hungover', 21: 'innocent', 22: 'innocent', 23: 'shocked', 30: 'shocked', 31: 'shocked', 32: 'innocent', 33: 'innocent'}
    B = lambda p, x=BX: (W('bia2w', p, BE[p], x, 1500, 800, 23, BE[23], shadow=(250, 22)) if p >= 20   # v2 sheet: phone always in hand
                         else W('bia2w', p, BE[p], x, 1500, 800, 13, BE[13], shadow=(250, 22)))
    D = lambda p, x=DX: (W('davi2w', p, DE[p], x, 1640, 900, 32, DE[32], shadow=(250, 24)) if p >= 30   # v2 sheet: holding Bia's phone
                         else W('davi2w', p, DE[p], x, 1640, 900, 23, DE[23], shadow=(250, 24)))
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

    keys = ['MM-B%02d' % i for i in range(1, 9)] + ['MM-D%02d' % i for i in range(1, 8)] + ['MM-P01', 'MM-P02']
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

    def over_card(name, key, t, gap=0.06, tail=0.15, trans='dissolve'):    # a line heard over a phone close-up
        a = t + gap; audio.append((A + key + '.wav', a, 0, None, 1.0))
        shots.append(dict(t0=t, t1=a + L[key] + tail, card=K + name, trans=trans)); return shots[-1]['t1']

    def say_then_card(ch, key, t, cut_after, name, z=1.75, gap=0.06, tail=0.4, ping=False):   # cut to a phone close-up mid-line
        a = t + gap; cut = a + cut_after
        shots.append(dict(t0=t, t1=cut, set=SOFA, cam=(hx_face(ch), frame_y(ch, z), z), trans='dissolve', chars=[ch],
                          talk=[line(ch, key, a)]))
        shots.append(dict(t0=cut, t1=a + L[key] + tail, card=K + name, trans='cut'))
        if ping: audio.append((X + 'sfx_ping.wav', cut + 0.05, 0, None, 0.5))
        return shots[-1]['t1']

    # v2 (user: "Bia should be holding her phone the entire time"; Davi holds it when he says it's typing): Bia in the
    # phone-in-hand sheet until she hands it over after Paçoca's confession; from then on Davi holds it.
    t = say(B(22), 'MM-B01', 0.0, gap=0.1, trans=None, push=0.16)
    # v3 (user: "the transition from the first scene Bia to Davi is abrupt"): a wide of the room where Davi shuffles in
    # from the right while Bia stares at her phone, then his close-up
    dw = D(20, 1060)
    shots.append(dict(t0=t, t1=t + 1.5, set=SOFA, cam=(472, 1680 - 839 / 1.05, 1.05), trans='dissolve',
                      chars=[B(22), dw], walk={1: -370}))
    t = shots[-1]['t1']
    t = say(D(20), 'MM-D01', t, gap=0.0)
    t = say(B(23), 'MM-B02', t)
    t = say(D(21), 'MM-D02', t)
    t = say_then_card(B(11), 'MM-B03', t, 1.35, 'msg_mm.png')                 # on "Olha o que eu escrevi:" → her message
    t = over_card('msg_mm.png', 'MM-D03', t, trans='cut')                     # "você tá vesga nessa foto" over the selfie
    t = say_then_card(B(20), 'MM-B04', t, 1.3, 'apagar_mm.png')               # "Apagar para mim?!" → the delete menu
    t = say(D(21), 'MM-D04', t)
    t = say(B(22), 'MM-B05', t)
    # B06 "Foi o Paçoca!": ONE pulled-back shot, Bia pointing DOWN from the sofa (phone on her knee), finger short of Paçoca
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Bp = B(21, 560); Bp = B(21, 560 + (edge(Pr, +1) + 15 - edge(Bp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Bp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['MM-B06'] + 0.5, set=SOFA, cam=(cxb, 1680 - 839 / zb, zb),
                      trans='dissolve', push=0.04, chars=[Pr, Bp], talk=[line(Bp, 'MM-B06', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession; on "Ela escreveu" (1.43 s into P01) cut to the midnight selfie flashback
    a = t + 0.2; cut = a + 1.43
    pu = P(5, 'unimpressed'); MED = (hx(pu), pu.y - pu.h * 0.58, 2.0); PCU = (hx(pu), pu.y - pu.h * 0.66, 2.6)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'MM-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['MM-P01'] + 0.5, card=K + 'selfie_mm.png', trans='cut', push=0.06))
    t = shots[-1]['t1']
    # now Davi has her phone: "Caralho... ele tá digitando" on him reading it, then the "digitando..." screen
    audio.append((X + 'sfx_typing.wav', t + 0.05, 0, None, 0.35))
    t = say_then_card(D(30), 'MM-D05', t, 1.15, 'digitando_mm.png', tail=0.5)
    t = say(D(30), 'MM-D06', t)
    t = say(B(13), 'MM-B07', t)                                               # she gave him the phone: hands on her cheeks
    t = say_then_card(D(31), 'MM-D07', t, 0.3, 'quem_mm.png', gap=0.4, tail=0.8, ping=True)   # "Quem é?" showing the screen
    t = say(B(13), 'MM-B08', t, tail=0.4)
    # Paçoca to the viewer; on "Eu?" (~5.6 s into P02) cut to him in his bed with the sleep mask, held
    a = t + 0.2; eu = a + 5.6
    p6 = P(6, 'smug')
    shots.append(dict(t0=t, t1=eu, set=SOFA, cam=PCU, trans='dissolve', push=0.05, chars=[p6], talk=[line(p6, 'MM-P02', a)]))
    pc = Char('pac', 17, 'cama', PX, 1500, 470)              # a held drawing (its mouth is drawn): no lip sync
    shots.append(dict(t0=eu, t1=a + L['MM-P02'] + 2.0, set=SOFA, cam=(PX, 1500 - 240, 2.0), trans='cut', push=0.05, chars=[pc]))
    t = shots[-1]['t1']

    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    amb = 'public/audio/amb/amb_living.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
