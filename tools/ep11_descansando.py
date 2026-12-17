"""Ep. 11 "Só Descansando os Olhos" (2026-12-16). Format v6: adults only, 61+ s, 2 bleeped swears (Marcão "caralho",
Cláudia "merda"), no cards / audience / name tags, faint logo, soft ending.
Cast: Cláudia ('mae', red dress poses 9 sit, 10 hands on hips, 11 arms crossed, 12 wave), Marcão ('marcao': 6 sit with
remote, 4 asleep remote on belly, 5 jolt awake, 1 standing point), Paçoca (middle cushion). Sofa set.
Voices: flow bswOHO27qgYfaIvXfNPq, cut by tools/split_takes_ep11.py. Close-ups: tools/cards_ep11.py.
Ending: Paçoca hugging Cláudia's pillow (Canva MAHd6E_ni24, keyed by tools/key_static.py).
render: python3 tools/scene.py ep11_descansando "out/Foi o Pacoca Ep11 So Descansando os Olhos.mp4" """
import subprocess
from scene import Char, fit, img
import numpy as np

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'; X = 'public/audio/sfx/'


def dur(key):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                 A + key + '.wav'], capture_output=True, text=True).stdout)


def scene():
    SOFA = S + 'set_sofa.png'
    # v2 (user 2026-12-16): whoever talks is CENTRED in frame (close-up, z 2.8), so everyone sits where a centred
    # close-up fits inside the 944-wide set: Cláudia x 200, Paçoca 478, Marcão 750; seated feet on the floor (y 1500)
    # v7 (user 2026-12-16: "create Marcão's head attached to his shirt in Canva and just move his mouth, same for
    # Cláudia"): Marcão and Cláudia are WHOLE drawings (tools/whole_puppet.py; Canva MAHd7-PtV-k, MAHd7zBeVyE,
    # MAHd7wzWn7o, MAHd7ygPsCQ), only the mouth moves. The old puppet calls map to the nearest drawing, same height.
    HM = fit('marcao', 5, 'neutral', 760, 1500, 800, 0).h; HC = fit('mae', 9, 'neutral', 218, 1500, 880, 0).h
    HCS = fit('mae', 10, 'neutral', 222, 1640, 880, 0).h
    WM = {'neutral': (0, 'neutral'), 'look_left': (1, 'look_left'), 'smug': (2, 'smug'), 'scared': (3, 'worried'),
          'determined': (3, 'worried'), 'unimpressed': (6, 'sleepy'), 'shocked': (4, 'shocked')}
    WC = {'suspicious': (0, 'suspicious'), 'smug': (1, 'smug'), 'angry': (2, 'angry'), 'unimpressed': (3, 'unimpressed')}
    WS = {(10, 'suspicious'): (4, 'suspicious'), (11, 'angry'): (5, 'angry'), (10, 'neutral'): (6, 'neutral'),
          (12, 'unimpressed'): (7, 'unimpressed'), (10, 'smug'): (4, 'suspicious')}
    def C(pose, e):
        i, e2 = WC.get(e, (0, 'suspicious')); return Char('maew', i, e2, 218, 1500, HC, shadow=(220, 20))
    def CS(pose, e):
        i, e2 = WS.get((pose, e), (4, 'suspicious')); return Char('maew', i, e2, 222, 1640, HCS, shadow=(240, 24))
    def M(pose, e):
        i, e2 = WM.get(e, (0, 'neutral'))
        if pose == 4: i, e2 = 4, 'shocked'
        return Char('marcaow', i, e2, 760, 1500, HM * (1.1 if i == 4 else 1.0), shadow=(250, 22))
    P = lambda pose, e: fit('pac', pose, e, 470, 1203, 350, 0, shadow=(240, 26), blink='blink')
    # Marcão asleep: whole drawing MAHd6gA1F_k (2 mouth frames); its spread arms make it wide, so it is sized to fit
    # between Cláudia's right edge and the set's edge
    _s = Char('marcao', 9, 'sleep', 0, 1500, 100); _w = (_s.bb[2] - _s.bb[0]) / (_s.bb[3] - _s.bb[1])
    SLEEP = Char('marcao', 9, 'sleep', 650, 1500, 540 / _w, shadow=(250, 22))

    def head(c, f=0.86, dx=0, dy=0, z=2.0):          # camera kept inside the 944-wide set
        x, y = c.head_world(f); m = 540 / z; return (min(max(x + dx, m), 944 - m), y + dy, z)

    def hx(ch):                                       # world x of the HEAD (centre of the top 30% of the figure)
        a = img(ch.path('X'))[..., 3] > 128; x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0)
        xs = np.nonzero(a[y0:y0 + int(0.3 * (y1 - y0))].any(0))[0]
        return ch.x + ((xs.min() + xs.max()) / 2 - (x0 + x1) / 2) * sc

    def edge(ch, side):                               # world x of a figure's left / right edge
        x0, y0, x1, y1 = ch.bb; sc = ch.h / (y1 - y0); return ch.x + ((x0 if side < 0 else x1) - (x0 + x1) / 2) * sc

    keys = ['EP11-C%02d' % i for i in range(1, 11)] + ['EP11-M%02d' % i for i in range(1, 9)] + ['EP11-P01', 'EP11-P02b', 'EP11-SNORE']
    L = {k: dur(k) for k in keys}
    shots, audio = [], []

    def line(ch, key, at):
        audio.append((A + key + '.wav', at, 0, None, 1.0))
        return (ch, key, at, 0.0, L[key])

    def say(ch, key, t, gap=0.06, tail=0.06, z=2.15, **kw):
        """a speaking shot: close-up CENTRED on the speaker"""
        a = t + gap; y = ch.head_world(0.80)[1]; x = hx(ch); m = 540 / z
        if not m <= x <= 944 - m:
            dx = min(max(x, m), 944 - m) - x
            ch = Char(ch.c, ch.pose, ch.expr, ch.x + dx, ch.y, ch.h, shadow=ch.shadow, blink=ch.blink); x += dx
        shots.append(dict(t0=t, t1=a + L[key] + tail, set=SOFA, cam=(x, y + 90, z), trans=kw.pop('trans', 'dissolve'),
                          chars=[ch], talk=[line(ch, key, a)], **kw))
        return shots[-1]['t1']

    def card(path, t, d, trans='dissolve'):
        shots.append(dict(t0=t, t1=t + d, card=K + path, trans=trans))
        return t + d

    def snore(at, n=1, vol=0.8):
        out = []
        for i in range(n):
            s0 = at + i * (L['EP11-SNORE'] + 0.35)
            audio.append((A + 'EP11-SNORE.wav', s0, 0, None, vol)); out.append((SLEEP, 'EP11-SNORE', s0, 0, L['EP11-SNORE']))
        return out

    TWO = (480, 1130, 1.0)
    pac = P(0, 'neutral')

    # establishing (silent): Cláudia dressed up in front of the sofa, Marcão glued to the TV
    t = say(CS(10, 'suspicious'), 'EP11-C01', 0.0, gap=0.05, trans=None)
    t = say(M(5, 'neutral'), 'EP11-M01', t)
    t = card('tv_ep11_live.png', t, 1.0)
    t = say(CS(11, 'angry'), 'EP11-C02', t, snap=(0.06 + 1.9, 1.1))
    t = say(M(5, 'look_left'), 'EP11-M02', t, gap=0.2)
    t = say(CS(10, 'neutral'), 'EP11-C03', t)
    t = say(M(5, 'determined'), 'EP11-M03', t)
    # she sits down next to him (silent wide), then the promise
    shots.append(dict(t0=t, t1=t + 0.9, set=SOFA, cam=TWO, trans='dissolve', chars=[C(9, 'suspicious'), pac, M(0, 'look_left')]))
    t += 0.9
    t = say(C(9, 'suspicious'), 'EP11-C04', t)
    t = say(M(5, 'smug'), 'EP11-M04', t)
    t = say(C(9, 'smug'), 'EP11-C05', t, tail=0.3)
    # 90 minutes later: the clock, then Marcão asleep (whole drawing), snoring, remote on his belly
    audio.append((X + 'sfx_whistle.wav', t + 0.2, 0, None, 0.35))
    t = card('clock_ep11.png', t, 1.5)
    shots.append(dict(t0=t, t1=t + 3.4, set=SOFA, cam=TWO, trans='dissolve', push=0.05,
                      chars=[C(9, 'unimpressed'), SLEEP], talk=snore(t + 0.2, 2)))
    t += 3.4
    # the snore, close and centred on him
    shots.append(dict(t0=t, t1=t + L['EP11-SNORE'] + 0.5, set=SOFA, cam=(hx(SLEEP), SLEEP.y - SLEEP.h * 0.6, 2.0),
                      trans='dissolve', push=0.04, chars=[SLEEP], talk=snore(t + 0.15, 1, 0.9)))
    t = shots[-1]['t1']
    t = say(C(9, 'angry'), 'EP11-C06', t, snap=(0.06 + 1.1, 1.12))
    t = say(M(4, 'shocked'), 'EP11-M05', t, trans=None, snap=(0.05, 1.08), z=1.7)
    # "Acabou faz uma hora, seu [bip]. Foi três a dois.": cut to the full-time score on "Foi três a dois"
    t = say(C(9, 'angry'), 'EP11-C07', t)
    tv = shots[-1]['talk'][0][2] + 1.95; end = shots[-1]['t1']; shots[-1]['t1'] = tv
    shots.append(dict(t0=tv, t1=end + 0.05, card=K + 'tv_ep11_end.png', trans=None))
    t = shots[-1]['t1']
    t = say(M(5, 'scared'), 'EP11-M06', t)
    t = say(C(9, 'suspicious'), 'EP11-C08', t)
    # blame: one pulled-back shot with BOTH (user 2026-12-16): Marcão standing, pointing at Paçoca on the sofa, the
    # fingertip stopping ~15 px short of him; camera between them, both whole in frame
    Pr = fit('pac', 0, 'unimpressed', 190, 1203, 350, 0, shadow=(240, 26), blink='blink'); gapx = -15   # room for Marcão's arm
    Mf = Char('marcaow', 5, 'shocked', 690, 1640, HM * 1.15, shadow=(250, 24))
    Mf = Char('marcaow', 5, 'shocked', Mf.x + (edge(Pr, +1) + gapx - edge(Mf, -1)), Mf.y, Mf.h, shadow=(250, 24))
    zb = 1.0; cxb = min(max((hx(Pr) + hx(Mf)) / 2, 540 / zb), 944 - 540 / zb)
    a = t + 0.06
    shots.append(dict(t0=t, t1=a + L['EP11-M07'] + 0.6, set=SOFA, cam=(cxb, Mf.y - Mf.h * 0.52, zb), trans='dissolve', push=0.04,
                      chars=[Pr, Mf], talk=[line(Mf, 'EP11-M07', a)]))
    t = shots[-1]['t1']
    # Paçoca's confessional, centred close
    a = t + 0.2; split = a + 3.6
    p5 = P(5, 'smug'); MED = (hx(p5), pac.y - pac.h * 0.58, 2.0); PCU = (hx(p5), pac.y - pac.h * 0.66, 2.6)
    shots.append(dict(t0=t, t1=split, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[P(5, 'unimpressed')],
                      talk=[line(P(5, 'unimpressed'), 'EP11-P01', a)]))
    shots.append(dict(t0=split, t1=a + L['EP11-P01'] + 0.3, set=SOFA, cam=PCU, trans='glide', glide_from=MED, push=0.04,
                      chars=[P(6, 'smug')], talk=[(P(6, 'smug'), 'EP11-P01', a, 0, L['EP11-P01'])]))
    t = shots[-1]['t1']
    # Cláudia goes to bed alone; Marcão nods off again
    t = say(CS(12, 'unimpressed'), 'EP11-C09', t)
    t = say(M(5, 'unimpressed'), 'EP11-M08', t, gap=0.2)
    t = say(CS(10, 'smug'), 'EP11-C10', t)
    shots.append(dict(t0=t, t1=t + L['EP11-SNORE'] + 0.5, set=SOFA, cam=(hx(SLEEP), SLEEP.y - SLEEP.h * 0.6, 2.0),
                      trans='dissolve', push=0.04, chars=[SLEEP], talk=snore(t + 0.15, 1, 0.8)))
    t = shots[-1]['t1']
    # Paçoca to the viewer, centred close: "Quem desligou o despertador?" ... on "Fui eu." cut to him in Marcão's
    # place in the bed (Canva MAHd6mfgtRY), held 2 s after the line; Marcão snores faintly from the living room
    a = t + 0.2; fui = a + 2.28; end = a + L['EP11-P02b']
    shots.append(dict(t0=t, t1=fui, set=SOFA, cam=PCU, trans='dissolve', push=0.06,
                      chars=[P(5, 'smug')], talk=[line(P(5, 'smug'), 'EP11-P02b', a)]))
    snore(end + 0.4, 1, 0.3)
    shots.append(dict(t0=fui, t1=end + 2.0, card=K + 'bed_ep11.png', trans=None))
    t = shots[-1]['t1']
    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, 28.4 - d)
        audio.append(('public/audio/amb/amb_living.wav', sh['t0'], o, o + d, 0.3, 'highpass=f=250:poles=2,highpass=f=250:poles=2'))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
