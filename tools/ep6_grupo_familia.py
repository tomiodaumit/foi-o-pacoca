"""Ep. 6 "O Grupo da Família" (2026-12-15). Format v6: adults only, 61+ s, 3 bleeped swears (Cláudia "merda",
"filha da puta", Paçoca "caralho"), no cards / audience / name tags, faint logo, soft ending.
Cast: Tia Neide, Mãe Cláudia (puppet 'mae'), Paçoca. Script: Claude Doc S26hWHiHB3GDUMzbiPEAAN (Ep. 6).
Voices: flow 0K5pEJ68TbEXQGXm734K, cut by tools/split_takes_ep6.py. Chat close-ups: tools/chat_card_ep6.py.
Art: Cláudia poses 0 sit, 4 sit arms crossed, 5 sit hand on chest, 6 stand karaoke mic + beer (MAHd1GVIKQs);
heads EXPR + blink/look_right/look_left/look_down (derived). Neide poses 5 sit reading phone, 6 sit relaxed point
left, 7 sit filming + chope (MAHd1GI5jN8). Boteco set MAHd1JNowN4.
render: python3 tools/scene.py ep6_grupo_familia "out/Foi o Pacoca Ep6 O Grupo da Familia.mp4" """
import subprocess
from scene import Char, fit

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'; X = 'public/audio/sfx/'


def dur(key):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                 A + key + '.wav'], capture_output=True, text=True).stdout)


def scene():
    SOFA, BAR = S + 'set_sofa.png', S + 'set_boteco.png'
    # sofa: Cláudia left, Paçoca on the middle cushion, Neide right; feet on the floor (y 1500)
    C = lambda pose, e: fit('mae', pose, e, 195, 1500, 880, 0, shadow=(220, 20), blink='blink')
    N = lambda pose, e: fit('neide', pose, e, 765, 1500, 800, 0, shadow=(230, 20), blink='blink')
    P = lambda pose, e: fit('pac', pose, e, 478, 1203, 350, 0, shadow=(240, 26), blink='blink')
    # boteco flashback: Cláudia at the karaoke corner, Neide on a chair at the front table, filming
    Cbar = lambda e: fit('mae', 6, e, 690, 1330, 820, 2, shadow=(260, 26))
    Nbar = lambda e: fit('neide', 7, e, 560, 1130, 560, 0, shadow=(200, 18))
    subprocess.run(['python3', 'tools/key_static.py', S + 'pacoca_tongue.png', 'public/kit2/talk_pac3f7_tongue_X.png'], check=True)

    def head(c, f=0.86, dx=0, dy=0, z=2.0):          # camera kept inside the 944-wide sets
        x, y = c.head_world(f); m = 540 / z; return (min(max(x + dx, m), 944 - m), y + dy, z)

    keys = ['EP6-N%02d' % i for i in range(1, 10)] + ['EP6-C%02d' % i for i in range(1, 10)] + ['EP6-P01', 'EP6-P02', 'EP6-P03']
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

    def card(path, key, t, gap=0.15, tail=0.25):
        a = t + gap
        shots.append(dict(t0=t, t1=a + L[key] + tail, card=K + path, trans='dissolve'))
        audio.append((A + key + '.wav', a, 0, None, 1.0))
        return shots[-1]['t1']

    CU = lambda c, z=1.8: head(c, 0.80, dy=95, z=z)            # sitting close-up
    TWO = (480, 1130, 1.0)
    pac = P(0, 'neutral')

    # hook: all three on the sofa; Neide reading her phone
    t = say(N(5, 'smug'), 'EP6-N01', TWO, 0.0, chars=[C(0, 'look_right'), pac, N(5, 'smug')], trans=None, push=0.06)
    t = say(C(5, 'smug'), 'EP6-C01', CU(C(5, 'smug')), t, snap=(0.06 + 0.5, 1.1))
    # the message, read line by line (what she reads is seen)
    audio.append((X + 'sfx_ping.wav', t, 0, None, 0.45))
    t = card('chat_ep6_1.png', 'EP6-N02', t)
    t = say(C(4, 'determined'), 'EP6-C02', CU(C(4, 'determined')), t)
    t = card('chat_ep6_2.png', 'EP6-N03', t)
    t = say(C(0, 'scared'), 'EP6-C03', CU(C(0, 'scared'), 1.95), t, snap=(0.06 + 0.5, 1.15), tail=0.2)
    t = card('chat_ep6_3.png', 'EP6-N04', t, tail=0.6)
    t = say(C(5, 'embarrassed'), 'EP6-C04', CU(C(5, 'embarrassed')), t)
    t = say(N(5, 'look_left'), 'EP6-N05', CU(N(5, 'look_left')), t)
    t = say(C(4, 'angry'), 'EP6-C05', CU(C(4, 'angry'), 1.9), t, snap=(0.06 + L['EP6-C05'] - 0.9, 1.15))
    # blame: Neide points (relaxed) at Paçoca on the middle cushion
    t = say(N(6, 'innocent'), 'EP6-N06', TWO, t, chars=[C(4, 'look_right'), P(0, 'unimpressed'), N(6, 'innocent')], tail=0.3)
    # Paçoca's confessional, close (user: zoom in when he talks); glide in on "karaokê de sofrência"
    a = t + 0.2; split = a + 5.0
    MED = head(P(0, 'neutral'), 0.78, dy=90, z=2.3); PCU = head(P(0, 'neutral'), 0.82, dy=20, z=3.0)
    shots.append(dict(t0=t, t1=split, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[P(5, 'smug')],
                      talk=[line(P(5, 'smug'), 'EP6-P01', a)]))
    shots.append(dict(t0=split, t1=a + L['EP6-P01'] + 0.3, set=SOFA, cam=PCU, trans='glide', glide_from=MED, push=0.04,
                      chars=[P(6, 'smug')], talk=[(P(6, 'smug'), 'EP6-P01', a, 0, L['EP6-P01'])]))
    t = shots[-1]['t1']
    # flashback, boteco: Cláudia sings (badly), then Paçoca's voice over it and over Neide filming at the next table
    t = say(Cbar('happy'), 'EP6-C06', head(Cbar('happy'), 0.75, dy=120, z=1.6), t, set=BAR, gap=0.25, push=0.08,
            snap=(0.25 + L['EP6-C06'] - 1.3, 1.12))
    a = t + 0.05; cut = a + 2.2
    shots.append(dict(t0=t, t1=cut, set=BAR, cam=head(Cbar('happy'), 0.75, dy=120, z=1.9), trans=None, push=0.04,
                      chars=[Cbar('happy')]))
    audio.append((A + 'EP6-P02.wav', a, 0, None, 1.0))
    shots.append(dict(t0=cut, t1=a + L['EP6-P02'] + 0.3, set=BAR, cam=head(Nbar('smug'), 0.7, dy=60, z=1.9),
                      trans='dissolve', push=0.06, chars=[Nbar('smug')]))
    t = shots[-1]['t1']
    # button, back on the sofa
    t = say(C(0, 'suspicious'), 'EP6-C07', CU(C(0, 'suspicious')), t, gap=0.2)
    t = say(N(0, 'innocent'), 'EP6-N07', CU(N(0, 'innocent')), t, gap=0.7)
    t = say(C(4, 'unimpressed'), 'EP6-C08', CU(C(4, 'unimpressed')), t)
    t = say(N(0, 'innocent'), 'EP6-N08', CU(N(0, 'innocent')), t, gap=0.3)
    t = say(C(0, 'smug'), 'EP6-C09', TWO, t, chars=[C(0, 'smug'), P(0, 'neutral'), N(0, 'look_left')], gap=0.4)
    t = say(N(0, 'smug'), 'EP6-N09', TWO, t, chars=[C(0, 'look_right'), P(0, 'neutral'), N(0, 'smug')], tail=0.3)
    # Paçoca to the viewer, close: secret lean, then the tongue-out smile (Canva MAHd067dQQM)
    a = t + 0.2; end = a + L['EP6-P03'] + 0.05
    shots.append(dict(t0=t, t1=end, set=SOFA, cam=PCU, trans='dissolve', push=0.06,
                      chars=[P(5, 'smug')], talk=[line(P(5, 'smug'), 'EP6-P03', a)]))
    p5 = P(5, 'smug'); tongue = Char('pac', 7, 'tongue', p5.x, p5.y, p5.h * 0.97, shadow=(240, 26))
    shots.append(dict(t0=end, t1=end + 2.0, set=SOFA, cam=PCU, trans=None, push=0.03, chars=[tongue]))
    t = shots[-1]['t1']
    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.14, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, 28.4 - d)
        audio.append(('public/audio/amb/amb_living.wav', sh['t0'], o, o + d, 0.3, 'highpass=f=250:poles=2,highpass=f=250:poles=2'))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
