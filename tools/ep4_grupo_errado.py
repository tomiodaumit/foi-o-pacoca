"""Ep. 4 "Mandei no Grupo Errado" (2026-12-15). Format v6: adults only, 61+ s, bleeped swears (Dirce "Puta que pariu",
"porra"), no cards / audience / name tags, faint logo, soft ending. Cast: Vovó Dirce, Tia Neide, Paçoca.
Script: Claude Doc S26hWHiHB3GDUMzbiPEAAN (Ep. 4). Voices: flow Dd195hSs5MUg7krtkt2z, cut by tools/split_takes_ep4.py.
Art: Dirce poses 6 recording (phone in both hands, standing), 7 sit phone at ear, 8 sit relaxed point left (Canva
MAHd0ITXDC0, green); heads + reading/at_left/eyes_up/at_right (derived). Neide pose 1 stand phone at ear (kitchen).
Group-chat close-ups: tools/chat_card.py.
render: python3 tools/scene.py ep4_grupo_errado "out/Foi o Pacoca Ep4 Mandei no Grupo Errado.mp4" """
import subprocess
from scene import Char, fit

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'; X = 'public/audio/sfx/'


def dur(key):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                 A + key + '.wav'], capture_output=True, text=True).stdout)


def scene():
    KIT, SOFA = S + 'set_kitchen_closed.png', S + 'set_sofa.png'
    # living room: Paçoca naps on the LEFT cushion, Dirce on the right (her point goes left, to him); feet on the floor
    Dst = lambda e: fit('dirce', 6, e, 730, 1665, 1070, 4, shadow=(300, 30))       # standing, recording; no blink (user)
    Dsit = lambda pose, e: fit('dirce', pose, e, 735, 1500, 760, 1, shadow=(220, 20), blink='blink')
    P = lambda pose, e: fit('pac', pose, e, 265, 1203, 400, 0, shadow=(260, 26), blink='blink')
    nap = Char('pac', 0, 'blink', 265, 1203, 400, shadow=(260, 26))        # eyes shut: "eu tava dormindo"
    # kitchen: Neide on the phone at the counter
    Nph = lambda e: fit('neide', 1, e, 610, 1230, 900, 1, shadow=(300, 26), blink='blink')

    def head(c, f=0.86, dx=0, dy=0, z=2.0):          # camera kept inside the 944-wide set (no smeared edges)
        x, y = c.head_world(f); m = 540 / z; return (min(max(x + dx, m), 944 - m), y + dy, z)

    keys = ['EP4-D%02d' % i for i in range(1, 11)] + ['EP4-N%02d' % i for i in range(1, 7)] + ['EP4-P01', 'EP4-P02']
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

    def card(path, key, t, gap=0.2, tail=0.35):
        a = t + gap
        shots.append(dict(t0=t, t1=a + L[key] + tail, card=K + path, trans='dissolve'))
        audio.append((A + key + '.wav', a, 0, None, 1.0))
        return shots[-1]['t1']

    SCU = lambda c: head(c, 0.86, dy=120, z=1.85)              # standing close-up
    CU = lambda c, z=1.8: head(c, 0.80, dy=95, z=z)            # sitting close-up
    TWO = (500, 1130, 1.0)

    # hook: Dirce records the "five-minute" voice message; Paçoca asleep behind her
    t = say(Dst('smug'), 'EP4-D01', (500, 1180, 1.05), 0.0, chars=[nap, Dst('smug')], trans=None, push=0.06)
    t = say(Dst('suspicious'), 'EP4-D02', SCU(Dst('suspicious')), t, snap=(0.06 + 3.6, 1.12))
    t = say(Dst('smug'), 'EP4-D03', SCU(Dst('smug')), t, snap=(0.06 + L['EP4-D03'] - 1.6, 1.12))
    t = say(Dst('whisper'), 'EP4-D04', SCU(Dst('whisper')), t, snap=(0.06 + L['EP4-D04'] - 0.8, 1.15))
    audio.append((X + 'sfx_sent.wav', t - 0.02, 0, None, 0.5))
    # kitchen: Neide's phone pings, then she calls Dirce
    audio.append((X + 'sfx_ping.wav', t + 0.35, 0, None, 0.55))
    audio.append((X + 'sfx_ring.wav', t + 0.9, 0, 1.3, 0.35))
    t = say(Nph('suspicious'), 'EP4-N01', (560, 800, 1.35), t, set=KIT, gap=1.4, push=0.05)
    t = say(Dsit(7, 'neutral'), 'EP4-D05', CU(Dsit(7, 'neutral')), t)
    t = say(Nph('shocked'), 'EP4-N02', SCU(Nph('shocked')), t, set=KIT, snap=(0.06 + 0.7, 1.12))
    t = say(Dsit(7, 'shocked'), 'EP4-D06', CU(Dsit(7, 'shocked'), 1.9), t, snap=(0.06 + 0.15, 1.15), tail=0.2)
    # the group chat itself: 40 views, Marcão typing (what she says is seen)
    t = card('chat_grupo.png', 'EP4-N03', t)
    t = say(Dsit(7, 'furious'), 'EP4-D07', CU(Dsit(7, 'furious')), t, snap=(0.06 + L['EP4-D07'] - 0.7, 1.15))
    t = say(Nph('innocent'), 'EP4-N04', SCU(Nph('innocent')), t, set=KIT, tail=0.25)
    # blame: Dirce points left, finger stops short of the sleeping dog... who wakes up
    t = say(Dsit(8, 'at_left'), 'EP4-D08', TWO, t, chars=[P(0, 'unimpressed'), Dsit(8, 'at_left')],
            snap=(0.06 + L['EP4-D08'] - 0.75, 1.1), tail=0.3)
    # Paçoca's confessional: secret lean, glide in on "E concordo com a parte do pavê"
    a = t + 0.2; split = a + 8.45
    MED = head(P(0, 'neutral'), 0.78, dy=90, z=2.3); PCU = head(P(0, 'neutral'), 0.82, dy=20, z=3.0)   # zoomed in (user)
    shots.append(dict(t0=t, t1=split, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[P(5, 'smug')],
                      talk=[line(P(5, 'smug'), 'EP4-P01', a)]))
    shots.append(dict(t0=split, t1=a + L['EP4-P01'] + 0.4, set=SOFA, cam=PCU, trans='glide', glide_from=MED, push=0.04,
                      chars=[P(6, 'smug')], talk=[(P(6, 'smug'), 'EP4-P01', a, 0, L['EP4-P01'])]))
    t = shots[-1]['t1']
    # the reply arrives
    audio.append((X + 'sfx_ping.wav', t + 0.05, 0, None, 0.55))
    t = say(Dst('reading'), 'EP4-D09', SCU(Dst('reading')), t, gap=0.35)
    t = say(Nph('suspicious'), 'EP4-N05', SCU(Nph('suspicious')), t, set=KIT, tail=0.15)
    t = card('chat_grupo_joinha.png', 'EP4-D10', t, tail=0.8)
    t = say(Nph('shocked'), 'EP4-N06', SCU(Nph('shocked')), t, set=KIT, snap=(0.06 + 0.5, 1.12), tail=0.35)
    # button, to camera: secret lean, then a paw on his chest, delighted, on "Pela comida!" (no popcorn: user)
    a = t + 0.2; pop = a + 8.1
    shots.append(dict(t0=t, t1=pop, set=SOFA, cam=PCU, trans='dissolve', push=0.05,
                      chars=[P(5, 'smug')], talk=[line(P(5, 'smug'), 'EP4-P02', a)]))
    end = a + L['EP4-P02'] + 0.05
    shots.append(dict(t0=pop, t1=end, set=SOFA, cam=PCU, trans='dissolve', push=0.04,
                      chars=[P(1, 'smug')], talk=[(P(1, 'smug'), 'EP4-P02', a, 0, L['EP4-P02'])]))
    # then he holds a big smile, tongue out (user): one whole drawing, Canva MAHd067dQQM (eyes open, 2 front legs), keyed by tools/key_static.py
    subprocess.run(['python3', 'tools/key_static.py', S + 'pacoca_tongue.png', 'public/kit2/talk_pac3f7_tongue_X.png'], check=True)
    p1 = P(1, 'smug'); tongue = Char('pac', 7, 'tongue', p1.x, p1.y, p1.h * 0.97, shadow=(260, 26))
    shots.append(dict(t0=end, t1=end + 2.0, set=SOFA, cam=PCU, trans=None, push=0.03, chars=[tongue]))
    t = shots[-1]['t1']
    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.14, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, 28.4 - d)
        audio.append(('public/audio/amb/amb_living.wav', sh['t0'], o, o + d, 0.3, 'highpass=f=250:poles=2,highpass=f=250:poles=2'))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
