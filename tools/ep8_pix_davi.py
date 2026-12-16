"""Ep. 8 "O Pix do Davi" (2026-12-16). Format v6: adults only, 61+ s, 3 bleeped swears (Cláudia "porra", Davi
"merda", "caralho"), no cards / audience / name tags, faint logo, soft ending.
Cast: Mãe Cláudia ('mae'), Davi ('davi2'), Paçoca. Script: Claude Doc S26hWHiHB3GDUMzbiPEAAN (Ep. 8).
Voices: flow QxVK7acCZI3SwXCBiTYU, cut by tools/split_takes_ep8.py. Close-ups: tools/cards_ep8.py.
Art: Davi poses 3 sit pleading, 4 sit phone, 5 sit slumped (MAHd43WYSdY) + heads pleading/devastated (MAHd4yJzv0M);
Cláudia poses 7 sit typing phone, 8 sit lean right reading phone (MAHd49sjeqg).
render: python3 tools/scene.py ep8_pix_davi "out/Foi o Pacoca Ep8 O Pix do Davi.mp4" """
import subprocess
from scene import Char, fit

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'; X = 'public/audio/sfx/'


def dur(key):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                 A + key + '.wav'], capture_output=True, text=True).stdout)


def scene():
    SOFA = S + 'set_sofa.png'
    # sofa: Cláudia left, Paçoca on the middle cushion, Davi right; feet on the floor (y 1500)
    C = lambda pose, e: fit('mae', pose, e, 195, 1500, 880, 0, shadow=(220, 20), blink='blink')
    D = lambda pose, e: fit('davi2', pose, e, 760, 1500, 840, 0, shadow=(240, 20), blink='blink')
    P = lambda pose, e: fit('pac', pose, e, 478, 1203, 350, 0, shadow=(240, 26), blink='blink')

    def head(c, f=0.86, dx=0, dy=0, z=2.0):          # camera kept inside the 944-wide set
        x, y = c.head_world(f); m = 540 / z; return (min(max(x + dx, m), 944 - m), y + dy, z)

    keys = ['EP8-D%02d' % i for i in range(1, 11)] + ['EP8-C%02d' % i for i in range(1, 10)] + ['EP8-P01', 'EP8-P02']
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

    def card(path, t, d):
        shots.append(dict(t0=t, t1=t + d, card=K + path, trans='dissolve'))
        return t + d

    CU = lambda c, z=1.8: head(c, 0.80, dy=95, z=z)
    TWO = (480, 1130, 1.0)
    pac = P(0, 'neutral')

    # hook: Davi pleading, close
    t = say(D(3, 'pleading_l'), 'EP8-D01', CU(D(3, 'pleading_l')), 0.0, trans=None, push=0.06)
    # the interrogation (wide first so we see where everyone sits)
    t = say(C(0, 'suspicious'), 'EP8-C01', TWO, t, chars=[C(0, 'suspicious'), pac, D(3, 'look_left')])
    t = say(D(3, 'innocent_l'), 'EP8-D02', CU(D(3, 'innocent_l')), t)
    t = say(C(4, 'suspicious'), 'EP8-C02', CU(C(4, 'suspicious')), t)
    t = say(D(0, 'nervous'), 'EP8-D03', CU(D(0, 'nervous')), t, gap=0.25)
    t = say(C(4, 'unimpressed'), 'EP8-C03', CU(C(4, 'unimpressed')), t)
    t = say(D(3, 'innocent_l'), 'EP8-D04', CU(D(3, 'innocent_l')), t)
    t = say(C(4, 'suspicious'), 'EP8-C04', CU(C(4, 'suspicious')), t)
    t = say(D(3, 'pleading_l'), 'EP8-D05', CU(D(3, 'pleading_l')), t)
    t = say(C(0, 'shocked'), 'EP8-C05', CU(C(0, 'shocked'), 1.9), t, snap=(0.06 + 0.2, 1.12))
    t = say(D(3, 'innocent_l'), 'EP8-D06', CU(D(3, 'innocent_l')), t)
    t = say(C(7, 'unimpressed'), 'EP8-C06', CU(C(7, 'unimpressed'), 1.6), t, tail=0.1)
    # the Pix goes out (what she sends is seen)
    audio.append((X + 'sfx_sent.wav', t + 0.15, 0, None, 0.5))
    t = card('pix_ep8.png', t, 1.5)
    # Davi's phone pings: the bet; she reads it off his screen
    audio.append((X + 'sfx_ping.wav', t + 0.1, 0, None, 0.55))
    shots.append(dict(t0=t, t1=t + 1.0, set=SOFA, cam=CU(D(4, 'nervous')), trans='dissolve', chars=[D(4, 'nervous')]))
    t += 1.0
    a = t + 0.06; cut = a + 2.4
    shots.append(dict(t0=t, t1=cut, card=K + 'bet_ep8.png', trans='dissolve'))
    audio.append((A + 'EP8-C07.wav', a, 0, None, 1.0))
    shots.append(dict(t0=cut, t1=a + L['EP8-C07'] + 0.1, set=SOFA, cam=CU(C(8, 'angry'), 1.9), trans=None,
                      snap=(0.05, 1.1), chars=[C(8, 'angry')], talk=[(C(8, 'angry'), 'EP8-C07', a, 0, L['EP8-C07'])]))
    t = shots[-1]['t1']
    # blame: Davi points (relaxed) at Paçoca on the middle cushion
    Dp = fit('davi2', 1, 'innocent_l', 830, 1500, 840, 0, shadow=(240, 20), blink='blink')   # longer arm on the redrawn pose:
    Pp = fit('pac', 0, 'unimpressed', 445, 1203, 350, 0, shadow=(240, 26), blink='blink')    # finger stops short of Paçoca
    t = say(Dp, 'EP8-D07', TWO, t, chars=[C(4, 'look_right'), Pp, Dp], tail=0.3)
    # Paçoca's confessional, close (user: zoom in when he talks)
    a = t + 0.2; split = a + 2.7
    MED = head(P(0, 'neutral'), 0.78, dy=90, z=2.3); PCU = head(P(0, 'neutral'), 0.82, dy=20, z=3.0)
    shots.append(dict(t0=t, t1=split, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[P(5, 'smug')],
                      talk=[line(P(5, 'smug'), 'EP8-P01', a)]))
    shots.append(dict(t0=split, t1=a + L['EP8-P01'] + 0.3, set=SOFA, cam=PCU, trans='glide', glide_from=MED, push=0.04,
                      chars=[P(6, 'smug')], talk=[(P(6, 'smug'), 'EP8-P01', a, 0, L['EP8-P01'])]))
    t = shots[-1]['t1']
    # the final whistle: the TV score, then Davi collapses
    audio.append((X + 'sfx_whistle.wav', t + 0.1, 0, None, 0.5))
    t = card('tv_ep8.png', t, 1.6)
    a = t + 0.06; cut = a + 1.35
    shots.append(dict(t0=t, t1=cut, card=K + 'tv_ep8.png', trans=None))
    audio.append((A + 'EP8-D08.wav', a, 0, None, 1.0))
    shots.append(dict(t0=cut, t1=a + L['EP8-D08'] + 0.2, set=SOFA, cam=CU(D(5, 'devastated')), trans='dissolve',
                      push=0.05, chars=[D(5, 'devastated')], talk=[(D(5, 'devastated'), 'EP8-D08', a, 0, L['EP8-D08'])]))
    t = shots[-1]['t1']
    # button
    t = say(C(5, 'smug'), 'EP8-C08', CU(C(5, 'smug')), t, gap=0.3)
    t = say(D(3, 'pleading_l'), 'EP8-D09', CU(D(3, 'pleading_l')), t)
    t = say(C(7, 'smug'), 'EP8-C09', CU(C(7, 'smug'), 1.6), t)
    t = say(D(0, 'shocked'), 'EP8-D10', CU(D(0, 'shocked'), 1.9), t, snap=(0.06 + 0.4, 1.15), tail=0.25)
    # Paçoca to the viewer, close: secret lean; on "Hoje tem picanha!" he stands up in a bib with fork and knife and
    # holds a sly smile (user 2026-12-16; Canva MAHd5BPkMfs, green, keyed by tools/key_static.py)
    subprocess.run(['python3', 'tools/key_static.py', S + 'pacoca_bib.png', 'public/kit2/talk_pac3f8_bib_X.png'], check=True)
    a = t + 0.2; pic = a + 7.35; end = a + L['EP8-P02']
    shots.append(dict(t0=t, t1=pic, set=SOFA, cam=PCU, trans='dissolve', push=0.06,
                      chars=[P(5, 'smug')], talk=[line(P(5, 'smug'), 'EP8-P02', a)]))
    p0 = P(0, 'neutral'); bib = Char('pac', 8, 'bib', p0.x, p0.y + 40, p0.h * 1.55, shadow=(220, 24))
    shots.append(dict(t0=pic, t1=end + 2.0, set=SOFA, cam=head(bib, 0.7, dy=120, z=1.9), trans=None, snap=(0.0, 1.06),
                      push=0.04, chars=[bib]))
    t = shots[-1]['t1']
    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.14, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, 28.4 - d)
        audio.append(('public/audio/amb/amb_living.wav', sh['t0'], o, o + d, 0.3, 'highpass=f=250:poles=2,highpass=f=250:poles=2'))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
