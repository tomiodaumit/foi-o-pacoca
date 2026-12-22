"""Posting nº 20 "Ensaio do Bloco" (05/01, 2026-12-22). Adults only, 2 bleeps (Cláudia "Puta que pariu", Marcão "Porra"),
NO follow closing shot.
Cast (WHOLE Canva drawings, only the mouth moves): Marcão with the surdo 'marcaow' 80 drum, 81 arms open, 82 point down,
83 hands on head (MAHedgqFXpA); Jorge 'jorgew' 20 tamborim, 21 shrug, 22 sneaking out, 23 hand on neck (MAHedmY6gRA);
Cláudia in nightgown + rollers 'maew' 70 hips, 71 phone, 72 point, 73 crossed (MAHedq9uKVs); Paçoca puppet 'pac'; ending =
Paçoca in a Carnaval collar + feather headdress, TALKING (MAHedp1CtEQ → talk_pac3f20_carnaval_<V>, smile painted out, puppet
mouths placed in code). Cards tools/cards_ep20.py (grupo_eb; flashback ensaio_eb = MAHedr7fg0I). music = an original ElevenLabs samba-enredo
bateria (flow F58ViWd49fkS55mjVdKQ, 450 credits) → music_samba.wav / music_samba_loop.wav, reused for the Carnaval episodes. Set: set_sofa.png. Voices flow F58ViWd49fkS55mjVdKQ, tools/split_takes_ep20.py (EB-*).
render: PYTHONPATH=tools python3 tools/scene.py ep20_ensaio "out/Foi o Pacoca 20 Ensaio do Bloco v1 raw.mp4" """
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
    JX, MX, PX, CX = 260, 690, 470, 260   # Jorge / Cláudia standing left (never together), Marcão standing right, Paçoca on the cushion
    SOFA = S + 'set_sofa.png'
    ME = {80: 'happy', 81: 'angry', 82: 'angry', 83: 'worried'}
    JE = {20: 'smug', 21: 'innocent', 22: 'sly', 23: 'worried'}
    CE = {70: 'angry', 71: 'suspicious', 72: 'angry', 73: 'angry'}
    M = lambda p, x=MX: W('marcaow', p, ME[p], x, 1640, 840, 81, ME[81], shadow=(250, 24))
    J = lambda p, x=JX, **k: W('jorgew', p, JE[p], x, 1640, 850, 21, JE[21], shadow=(250, 24), **k)
    C = lambda p, x=CX: W('maew', p, CE[p], x, 1640, 880, 70, CE[70], shadow=(250, 24))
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

    keys = ['EB-M%02d' % i for i in range(1, 7)] + ['EB-J%02d' % i for i in range(1, 4)] + ['EB-C%02d' % i for i in range(1, 9)] + ['EB-P01', 'EB-P02']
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

    def card(name, t, d, trans='dissolve'):
        shots.append(dict(t0=t, t1=t + d, card=K + name, trans=trans)); return t + d

    def say_then_card(ch, key, t, cut_after, name, z=1.75, gap=0.06, tail=0.4):   # cut to a close-up mid-line
        a = t + gap; cut = a + cut_after
        shots.append(dict(t0=t, t1=cut, set=SOFA, cam=(hx_face(ch), frame_y(ch, z), z), trans='dissolve', chars=[ch],
                          talk=[line(ch, key, a)]))
        shots.append(dict(t0=cut, t1=a + L[key] + tail, card=K + name, trans='cut'))
        return shots[-1]['t1']

    mk = {}                                                                      # music marks: the samba is loud while they play
    t = say(M(80), 'EB-M01', 0.0, gap=0.25, trans=None, push=0.16, z=1.6)
    t = say(J(20), 'EB-J01', t, z=1.45)
    audio.append((X + 'sfx_whistle.wav', t - 0.6, 0, None, 0.25))
    mk['stop'] = t
    t = say(C(70), 'EB-C01', t, gap=0.15)
    t = say(M(81), 'EB-M02', t)
    t = say(C(73), 'EB-C02', t)
    t = say(J(21), 'EB-J02', t, z=1.45)
    audio.append((X + 'sfx_ping.wav', t + 0.3, 0, None, 0.35))
    t = card('grupo_eb.png', t, 2.0)                                          # the building's group chat
    t = say(C(71), 'EB-C03', t)
    t = say(M(83), 'EB-M03', t)
    t = say(J(22, flip=True), 'EB-J03', t, z=1.45)                                    # sneaking out "comprar pão": mirrored, so he walks OUT to the left edge, thumb back at the room
    audio.append((X + 'sfx_door.wav', t - 0.1, 0, None, 0.5))
    t = say(C(72), 'EB-C04', t, gap=0.3)
    t = say(C(70), 'EB-C05', t)
    # M04 "Foi o Paçoca!": ONE pulled-back shot, Marcão pointing DOWN, finger short of Paçoca on the floor
    Pr = fit('pac', 0, 'unimpressed', 190, 1640, 350, 0, shadow=(240, 26), blink='blink')
    Mp = M(82, 600); Mp = M(82, 600 + (edge(Pr, +1) + 15 - edge(Mp, -1)))
    zb = 1.2; cxb = min(max((hx(Pr) + hx_face(Mp)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['EB-M04'] + 0.5, set=SOFA, cam=(cxb, min(Mp.y + 40 - 839 / zb, 1680 - 839 / zb), zb),
                      trans='dissolve', push=0.04, chars=[Pr, Mp], talk=[line(Mp, 'EB-M04', a)]))
    t = shots[-1]['t1']
    # Paçoca's confession; on "O Jorge trouxe" (~1.4 s into P01) cut to the midnight rehearsal flashback (groove under it)
    a = t + 0.2; cut = a + 1.4
    pu = P(5, 'unimpressed'); MED = (hx(pu), pu.y - pu.h * 0.58, 2.0); PCU = (hx(pu), pu.y - pu.h * 0.66, 2.6)
    shots.append(dict(t0=t, t1=cut, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pu], talk=[line(pu, 'EB-P01', a)]))
    shots.append(dict(t0=cut, t1=a + L['EB-P01'] + 0.5, card=K + 'ensaio_eb.png', trans='cut', push=0.06))
    mk['fb0'], mk['fb1'] = cut, a + L['EB-P01'] + 0.5
    t = shots[-1]['t1']
    t = say(C(72), 'EB-C06', t)
    t = say(M(83), 'EB-M05', t)
    t = say(C(70), 'EB-C07', t)
    t = say(M(83), 'EB-M06', t, gap=0.3)
    t = say(C(73), 'EB-C08', t, tail=0.4)
    # Paçoca to the viewer; on "Eu?" (~4.65 s into P02) cut to him in his Carnaval costume, still talking, held 2 s
    a = t + 0.2; eu = a + 4.65
    p6 = P(6, 'smug')
    shots.append(dict(t0=t, t1=eu, set=SOFA, cam=PCU, trans='dissolve', push=0.05, chars=[p6], talk=[line(p6, 'EB-P02', a)]))
    pc = Char('pac', 20, 'carnaval', 472, 1680, 1680)       # the whole costume scene as one talking drawing
    shots.append(dict(t0=eu, t1=a + L['EB-P02'] + 2.0, set=SOFA, cam=(472, 1155, 1.6), trans='cut', push=0.05, chars=[pc],
                      talk=[(pc, 'EB-P02', a, 0.0, L['EB-P02'])]))
    audio.append((X + 'sfx_partyhorn.wav', eu + 0.1, 0, None, 0.25))
    mk['end0'] = eu
    t = shots[-1]['t1']

    # samba bed (ElevenLabs music, 450 credits, music_samba.wav → seamless loop music_samba_loop.wav): one continuous track,
    # loud while they play (opening, flashback, costume ending) and down under the dialogue, 0.3 s crossfades between levels
    SAMBA = 'public/audio/music/music_samba_loop.wav'; XF = 0.3
    for s0, s1, g in [(0, mk['stop'], 0.34), (mk['stop'], mk['fb0'], 0.09), (mk['fb0'], mk['fb1'], 0.22),
                      (mk['fb1'], mk['end0'], 0.09), (mk['end0'], t, 0.26)]:
        a0 = max(0.0, s0 - XF / 2); d = s1 + XF / 2 - a0
        audio.append((SAMBA, a0, a0, a0 + d, g, f'afade=t=in:d={XF},afade=t=out:st={d - XF:.3f}:d={XF}'))
    amb = 'public/audio/amb/amb_living.wav'; la = dur(amb)
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, la - d - 0.1)
        audio.append((amb, sh['t0'], o, o + d, 0.3))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
