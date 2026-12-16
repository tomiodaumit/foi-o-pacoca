"""Ep. 11 "Só Descansando os Olhos" (2026-12-16). Format v6: adults only, 61+ s, 2 bleeped swears (Marcão "caralho",
Cláudia "merda"), no cards / audience / name tags, faint logo, soft ending.
Cast: Cláudia ('mae', red dress poses 9 sit, 10 hands on hips, 11 arms crossed, 12 wave), Marcão ('marcao': 6 sit with
remote, 4 asleep remote on belly, 5 jolt awake, 1 standing point), Paçoca (middle cushion). Sofa set.
Voices: flow bswOHO27qgYfaIvXfNPq, cut by tools/split_takes_ep11.py. Close-ups: tools/cards_ep11.py.
Ending: Paçoca hugging Cláudia's pillow (Canva MAHd6E_ni24, keyed by tools/key_static.py).
render: python3 tools/scene.py ep11_descansando "out/Foi o Pacoca Ep11 So Descansando os Olhos.mp4" """
import subprocess
from scene import Char, fit

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'; X = 'public/audio/sfx/'


def dur(key):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                 A + key + '.wav'], capture_output=True, text=True).stdout)


def scene():
    subprocess.run(['python3', 'tools/key_static.py', S + 'pacoca_pillow.png', 'public/kit2/talk_pac3f9_pillow_X.png'], check=True)
    SOFA = S + 'set_sofa.png'
    # sofa: Cláudia left, Paçoca on the middle cushion, Marcão right; seated feet on the floor (y 1500)
    C = lambda pose, e, **k: fit('mae', pose, e, 195, 1500, 880, 0, shadow=(220, 20), blink='blink', **k)
    CS = lambda pose, e: fit('mae', pose, e, 170, 1640, 880, 0, shadow=(240, 24), blink='blink')      # standing in front, clear of Paçoca
    M = lambda pose, e: fit('marcao', pose, e, 790, 1500, 860, 0, shadow=(250, 22), blink='blink')
    P = lambda pose, e: fit('pac', pose, e, 478, 1203, 350, 0, shadow=(240, 26), blink='blink')

    def head(c, f=0.86, dx=0, dy=0, z=2.0):          # camera kept inside the 944-wide set
        x, y = c.head_world(f); m = 540 / z; return (min(max(x + dx, m), 944 - m), y + dy, z)

    keys = ['EP11-C%02d' % i for i in range(1, 11)] + ['EP11-M%02d' % i for i in range(1, 9)] + ['EP11-P01', 'EP11-P02', 'EP11-SNORE']
    L = {k: dur(k) for k in keys}
    shots, audio = [], []

    def line(ch, key, at):
        audio.append((A + key + '.wav', at, 0, None, 1.0))
        return (ch, key, at, 0.0, L[key])

    def say(ch, key, cam, t, chars=None, gap=0.06, tail=0.06, **kw):
        a = t + gap
        shots.append(dict(t0=t, t1=a + L[key] + tail, set=kw.pop('set', SOFA), cam=cam, trans=kw.pop('trans', 'dissolve'),
                          chars=chars or [ch], talk=[line(ch, key, a)], **kw))
        return shots[-1]['t1']

    def card(path, t, d, trans='dissolve'):
        shots.append(dict(t0=t, t1=t + d, card=K + path, trans=trans))
        return t + d

    def snore(at, n=1, vol=0.8):
        for i in range(n): audio.append((A + 'EP11-SNORE.wav', at + i * (L['EP11-SNORE'] + 0.35), 0, None, vol))

    CU = lambda c, z=1.8: head(c, 0.80, dy=95, z=z)
    TWO = (480, 1130, 1.0)
    pac = P(0, 'neutral')

    # hook: Cláudia dressed up, standing in front of the sofa; Marcão glued to the final
    t = say(CS(10, 'suspicious'), 'EP11-C01', (470, 1120, 1.0), 0.0, trans=None, push=0.06,
            chars=[pac, M(6, 'neutral'), CS(10, 'suspicious')])
    t = say(M(6, 'neutral'), 'EP11-M01', CU(M(6, 'neutral')), t)
    t = card('tv_ep11_live.png', t, 1.0)
    t = say(CS(11, 'angry'), 'EP11-C02', CU(CS(11, 'angry')), t, snap=(0.06 + 1.9, 1.1))
    t = say(M(6, 'look_left'), 'EP11-M02', CU(M(6, 'look_left')), t, gap=0.2)
    t = say(CS(10, 'neutral'), 'EP11-C03', CU(CS(10, 'neutral')), t)
    t = say(M(6, 'determined'), 'EP11-M03', CU(M(6, 'determined')), t)
    # she sits down next to him
    t = say(C(9, 'suspicious'), 'EP11-C04', TWO, t, chars=[C(9, 'suspicious'), pac, M(6, 'look_left')])
    t = say(M(6, 'smug'), 'EP11-M04', CU(M(6, 'smug')), t)
    t = say(C(9, 'smug'), 'EP11-C05', CU(C(9, 'smug')), t, tail=0.3)
    # 90 minutes later: the clock, then Marcão asleep, remote on his belly, snoring
    audio.append((X + 'sfx_whistle.wav', t + 0.2, 0, None, 0.35))
    t = card('clock_ep11.png', t, 1.5)
    snore(t + 0.2, 2)
    shots.append(dict(t0=t, t1=t + 3.4, set=SOFA, cam=TWO, trans='dissolve', push=0.05,
                      chars=[C(9, 'unimpressed'), P(0, 'unimpressed'), M(4, 'blink')],
                      talk=[(M(4, 'blink'), 'EP11-SNORE', t + 0.2, 0, L['EP11-SNORE']),
                            (M(4, 'blink'), 'EP11-SNORE', t + 0.55 + L['EP11-SNORE'], 0, L['EP11-SNORE'])]))
    t += 3.4
    t = say(C(9, 'angry'), 'EP11-C06', CU(C(9, 'angry')), t, snap=(0.06 + 1.1, 1.12))
    t = say(M(5, 'shocked'), 'EP11-M05', CU(M(5, 'shocked'), 1.7), t, trans=None, snap=(0.05, 1.08))
    # "Acabou faz uma hora, seu [bip]. Foi três a dois.": cut to the full-time score on "Foi três a dois"
    a = t + 0.06; tv = a + 1.95
    shots.append(dict(t0=t, t1=tv, set=SOFA, cam=CU(C(9, 'angry')), trans='dissolve', chars=[C(9, 'angry')],
                      talk=[line(C(9, 'angry'), 'EP11-C07', a)]))
    shots.append(dict(t0=tv, t1=a + L['EP11-C07'] + 0.1, card=K + 'tv_ep11_end.png', trans=None))
    t = shots[-1]['t1']
    t = say(M(6, 'scared'), 'EP11-M06', CU(M(6, 'scared')), t)
    t = say(C(9, 'suspicious'), 'EP11-C08', CU(C(9, 'suspicious')), t)
    # blame: Marcão stands and points at Paçoca on the middle cushion; the finger stops short of him
    Mp = fit('marcao', 1, 'shocked', 905, 1640, 860, 0, shadow=(250, 24), blink='blink')
    Pp = fit('pac', 0, 'unimpressed', 400, 1203, 350, 0, shadow=(240, 26), blink='blink')
    t = say(Mp, 'EP11-M07', TWO, t, chars=[C(9, 'unimpressed'), Pp, Mp], tail=0.3)
    # Paçoca's confessional, close (rule: frame him close whenever he talks)
    a = t + 0.2; split = a + 3.6
    MED = head(P(0, 'neutral'), 0.78, dy=90, z=2.3); PCU = head(P(0, 'neutral'), 0.82, dy=20, z=3.0)
    shots.append(dict(t0=t, t1=split, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[P(5, 'unimpressed')],
                      talk=[line(P(5, 'unimpressed'), 'EP11-P01', a)]))
    shots.append(dict(t0=split, t1=a + L['EP11-P01'] + 0.3, set=SOFA, cam=PCU, trans='glide', glide_from=MED, push=0.04,
                      chars=[P(6, 'smug')], talk=[(P(6, 'smug'), 'EP11-P01', a, 0, L['EP11-P01'])]))
    t = shots[-1]['t1']
    # button: Cláudia goes to bed alone; Marcão is already drifting off
    t = say(CS(12, 'unimpressed'), 'EP11-C09', CU(CS(12, 'unimpressed')), t)
    t = say(M(4, 'unimpressed'), 'EP11-M08', CU(M(4, 'unimpressed')), t, gap=0.2)
    # her last line from the hallway (off screen), over him falling asleep again; then he snores
    a = t + 0.15
    audio.append((A + 'EP11-C10.wav', a, 0, None, 0.85))
    snore(a + L['EP11-C10'] + 0.2, 1, 0.7)
    shots.append(dict(t0=t, t1=a + L['EP11-C10'] + 1.2, set=SOFA, cam=(610, 1140, 1.35), trans='dissolve', push=0.05,
                      chars=[fit('pac', 0, 'look_left', 425, 1203, 350, 0, shadow=(240, 26), blink='blink'), M(4, 'blink')],
                      talk=[(M(4, 'blink'), 'EP11-SNORE', a + L['EP11-C10'] + 0.2, 0, L['EP11-SNORE'])]))
    t = shots[-1]['t1']
    # Paçoca to the viewer, close: secret lean; on "Eu?" cut to him hugging Cláudia's pillow, sly smile, held 2 s
    a = t + 0.2; eu = a + 6.1; end = a + L['EP11-P02']
    shots.append(dict(t0=t, t1=eu, set=SOFA, cam=PCU, trans='dissolve', push=0.06,
                      chars=[P(5, 'smug')], talk=[line(P(5, 'smug'), 'EP11-P02', a)]))
    p0 = P(0, 'neutral'); pillow = Char('pac', 9, 'pillow', p0.x, p0.y + 40, p0.h * 1.55, shadow=(220, 24))
    snore(end + 0.3, 1, 0.45)
    shots.append(dict(t0=eu, t1=end + 2.0, set=SOFA, cam=head(pillow, 0.7, dy=120, z=1.9), trans=None, snap=(0.0, 1.06),
                      push=0.04, chars=[pillow]))
    t = shots[-1]['t1']
    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, 28.4 - d)
        audio.append(('public/audio/amb/amb_living.wav', sh['t0'], o, o + d, 0.3, 'highpass=f=250:poles=2,highpass=f=250:poles=2'))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
