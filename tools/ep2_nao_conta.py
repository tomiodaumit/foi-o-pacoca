"""Ep. 2 "Não Conta Pra Ninguém" (2026-12-15). Format v6: adults only, 61+ s, bleeped swears (Dirce "caralho",
Neide "pariu"), no cards / audience / name tags, faint logo, soft ending. Cast: Vovó Dirce, Tia Neide, Paçoca.
Script: Claude Doc S26hWHiHB3GDUMzbiPEAAN (Ep. 2). Voices: flow XKNxzDdKVGKLUOS0YxOc, cut by tools/split_takes_ep2.py.
Art: Dirce poses 0 stand clasped, 1 sit lap, 2 biscuit, 3 sit whisper lean right, 4 stand hands on hips, 5 sit hand on
chest; heads neutral suspicious shocked smug blink look_right whisper furious. Neide poses 0 sit gossip hand, 1 stand
phone at ear, 2 sit eager lean left, 3 stand hands up, 4 sit hand on chest; heads ... blink look_left thrilled innocent.
render: python3 tools/scene.py ep2_nao_conta "out/Foi o Pacoca Ep2 Nao Conta Pra Ninguem.mp4" """
import subprocess
from scene import Char, fit

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'


def dur(key):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                 A + key + '.wav'], capture_output=True, text=True).stdout)


def scene():
    KIT, SOFA = S + 'set_kitchen_closed.png', S + 'set_sofa.png'   # fridge closed (user): Canva MAHdzuD0OWI
    # sofa: Dirce sits left of centre, Neide on the right cushion, clear space between them; feet on the floor (y 1500)
    DS, NS = (300, 1500, 760), (715, 1500, 800)
    Dsit = lambda pose, e: fit('dirce', pose, e, *DS, 1, shadow=(220, 20), blink='blink')
    Nsit = lambda pose, e: fit('neide', pose, e, *NS, 0, shadow=(230, 20), blink='blink')
    # standing on the floor in front of the sofa (confrontation)
    Dst = lambda e: fit('dirce', 4, e, 230, 1665, 1070, 4, shadow=(320, 30), blink='blink')
    Nst = lambda e: fit('neide', 3, e, 715, 1665, 1100, 3, shadow=(330, 30), blink='blink')
    # kitchen: Neide on the phone at the counter
    Nph = lambda e: fit('neide', 1, e, 610, 1230, 900, 1, shadow=(300, 26), blink='blink')
    # Paçoca on the middle cushion; poses 4 popcorn lounge, 5 secret lean, 6 paws crossed (user: "more personality")
    P = lambda pose, e: fit('pac', pose, e, 472, 1203, 400, 0, shadow=(260, 26), blink='blink')
    pac_floor = Char('pac', 2, 'unimpressed', 472, 1650, 300, shadow=(260, 24), blink='blink')

    def head(c, f=0.86, dx=0, dy=0, z=2.0):
        x, y = c.head_world(f); return (x + dx, y + dy, z)

    keys = ['EP2-D%02d' % i for i in range(1, 9)] + ['EP2-N%02d' % i for i in range(1, 11)] + ['EP2-P01', 'EP2-P02']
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

    CU = lambda c, z=1.8: head(c, 0.80, dy=95, z=z)           # sitting close-up (waist up; room for Neide's afro)
    SCU = lambda c: head(c, 0.86, dy=120, z=1.85)              # standing close-up
    TWO = (500, 1130, 1.0)

    # hook: Dirce leans in and whispers; snap on "namorada"
    t = say(Dsit(3, 'whisper'), 'EP2-D01', CU(Dsit(3, 'whisper'), 1.7), 0.0, trans=None, snap=(0.06 + 3.3, 1.15), push=0.05)
    t = say(Nsit(2, 'look_left'), 'EP2-N01', TWO, t, chars=[Dsit(3, 'look_right'), Nsit(2, 'look_left')])   # she looks AT Dirce (user)
    t = say(Dsit(3, 'whisper'), 'EP2-D02', CU(Dsit(3, 'whisper')), t)
    t = say(Nsit(4, 'shocked'), 'EP2-N02', CU(Nsit(4, 'shocked')), t, snap=(0.06 + 0.6, 1.12))
    t = say(Dsit(1, 'look_right'), 'EP2-D03', CU(Dsit(1, 'look_right')), t)
    t = say(Nsit(2, 'suspicious'), 'EP2-N03', CU(Nsit(2, 'suspicious')), t)
    t = say(Dsit(1, 'smug'), 'EP2-D04', CU(Dsit(1, 'smug')), t, snap=(0.06 + L['EP2-D04'] - 0.75, 1.12))
    t = say(Nsit(4, 'innocent'), 'EP2-N04', CU(Nsit(4, 'innocent')), t)
    t = say(Dsit(3, 'whisper'), 'EP2-D05', CU(Dsit(3, 'whisper')), t)
    t = say(Nsit(0, 'innocent'), 'EP2-N05', TWO, t, chars=[Dsit(1, 'suspicious'), Nsit(0, 'innocent')], tail=0.3)
    # kitchen: Neide on the phone, spilling everything
    t = say(Nph('shocked'), 'EP2-N06', (560, 800, 1.35), t, set=KIT, push=0.05, snap=(0.06 + 5.2, 1.12))
    t = say(Nph('smug'), 'EP2-N07', SCU(Nph('smug')), t, set=KIT, snap=(0.06 + L['EP2-N07'] - 1.2, 1.15), tail=0.3)
    # Paçoca's confessional: medium, glide in for the punch line ("Vida do Jorge")
    a = t + 0.2; split = a + 5.6
    MED = head(P(0, 'neutral'), 0.7, dy=170, z=1.55); PCU = head(P(0, 'neutral'), 0.78, dy=60, z=2.3)
    shots.append(dict(t0=t, t1=split, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[P(5, 'smug')],
                      talk=[line(P(5, 'smug'), 'EP2-P01', a)]))
    shots.append(dict(t0=split, t1=a + L['EP2-P01'] + 0.4, set=SOFA, cam=PCU, trans='glide', glide_from=MED, push=0.04,
                      chars=[P(6, 'unimpressed')], talk=[(P(6, 'unimpressed'), 'EP2-P01', a, 0, L['EP2-P01'])]))
    t = shots[-1]['t1']
    # confrontation: Dirce storms in, hands on hips; Neide still on the sofa
    t = say(Dst('furious'), 'EP2-D06', TWO, t, chars=[Dst('furious'), Nsit(0, 'shocked')], snap=(0.06 + 1.6, 1.15))
    t = say(Nsit(0, 'look_left'), 'EP2-N08', CU(Nsit(0, 'look_left')), t)
    t = say(Dst('furious'), 'EP2-D07', SCU(Dst('furious')), t, snap=(0.06 + L['EP2-D07'] - 0.6, 1.18))
    t = say(Nst('innocent'), 'EP2-N09', SCU(Nst('innocent')), t, tail=0.2)
    # Paçoca on the floor, unimpressed: he heard that
    shots.append(dict(t0=t, t1=t + 1.6, set=SOFA, cam=head(pac_floor, 0.55, dy=30, z=2.2), trans='dissolve',
                      chars=[pac_floor], push=0.04))
    t += 1.6
    # button: they sit back down; Dirce leans in again
    t = say(Dsit(3, 'whisper'), 'EP2-D08', TWO, t, chars=[Dsit(3, 'whisper'), Nsit(2, 'look_left')], push=0.04)
    t = say(Nsit(4, 'shocked'), 'EP2-N10', CU(Nsit(4, 'shocked'), 1.9), t, snap=(0.06 + 0.55, 1.18), tail=0.25)
    # button, to camera (user: "more personality"): leans in like telling a secret, then lounges with popcorn
    a = t + 0.2; pop = a + 7.0          # "E eu?" starts ~7.1 s into the (6% faster) clip
    WIDE = head(P(4, 'neutral'), 0.55, dy=40, z=2.05)       # close on the popcorn lounge
    shots.append(dict(t0=t, t1=pop, set=SOFA, cam=PCU, trans='dissolve', push=0.05,
                      chars=[P(5, 'smug')], talk=[line(P(5, 'smug'), 'EP2-P02', a)]))
    shots.append(dict(t0=pop, t1=a + L['EP2-P02'] + 1.8, set=SOFA, cam=WIDE, trans='dissolve', push=0.04,
                      snap=(L['EP2-P02'] - 7.0 - 0.6, 1.12),
                      chars=[P(4, 'neutral')], talk=[(P(4, 'neutral'), 'EP2-P02', a, 0, L['EP2-P02'])]))   # his normal eyes (user)
    t = shots[-1]['t1']
    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.14, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    for sh in shots:
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, 28.4 - d)
        audio.append(('public/audio/amb/amb_living.wav', sh['t0'], o, o + d, 0.3, 'highpass=f=250:poles=2,highpass=f=250:poles=2'))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
