"""Ep. 5 "Caiu a Luz no Fla-Flu" (2026-12-16). Format v6: adults only, 61+ s, 2 bleeped swears (Davi "caralho",
"puta que pariu"), no cards / audience / name tags, faint logo, soft ending.
Cast: Bia ('bia2', sofa left, pose 0 sit phone), Paçoca (middle cushion), Davi ('davi2', sofa right: 6 tense fists,
1 point, 5 slumped), Jorge off-screen. Script: Claude Doc S26hWHiHB3GDUMzbiPEAAN (Ep. 5).
Voices: flow 5zqdjVp0RBeEjSVZfayz, cut by tools/split_takes_ep5.py. TV close-ups: tools/cards_ep5.py.
Stills: tools/still_davi_boxers.py (flashback, Canva MAHd5kOF5jQ), pacoca_pastel.png (Canva MAHd5rSOs3U, ending).
Blackout: scene.py shot['dark'] (dim, cool) with Bia's phone torch as a warm pool of light until her phone dies.
render: python3 tools/scene.py ep5_luz_flaflu "out/Foi o Pacoca Ep5 Caiu a Luz no Fla-Flu.mp4" """
import subprocess
from scene import Char, fit

A = 'public/audio/pacoca/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'; X = 'public/audio/sfx/'


def dur(key):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                 A + key + '.wav'], capture_output=True, text=True).stdout)


def scene():
    subprocess.run(['python3', 'tools/key_static.py', S + 'pacoca_pastel.png', 'public/kit2/talk_pac3f9_pastel_X.png'], check=True)
    subprocess.run(['python3', 'tools/still_davi_boxers.py', 'smug'], check=True, capture_output=True)
    subprocess.run(['python3', 'tools/briefs_davi.py'], check=True, capture_output=True)   # briefs, not boxers (user 2026-12-16)
    SOFA, KIT = S + 'set_sofa.png', S + 'set_kitchen.png'
    # sofa: Bia left, Paçoca on the middle cushion, Davi right; feet on the floor (y 1500)
    B = lambda e: fit('bia2', 0, e, 200, 1500, 900, 0, shadow=(220, 20), blink='blink')
    D = lambda pose, e: fit('davi2', pose, e, 760, 1500, 840, 0, shadow=(240, 20), blink='blink')
    P = lambda pose, e: fit('pac', pose, e, 478, 1203, 350, 0, shadow=(240, 26), blink='blink')

    def head(c, f=0.86, dx=0, dy=0, z=2.0):          # camera kept inside the 944-wide set
        x, y = c.head_world(f); m = 540 / z; return (min(max(x + dx, m), 944 - m), y + dy, z)

    keys = ['EP5-D%02d' % i for i in range(1, 11)] + ['EP5-B%02d' % i for i in range(1, 9)] + ['EP5-P01', 'EP5-P02', 'EP5-J01']
    L = {k: dur(k) for k in keys}
    shots, audio = [], []
    b0 = B('bored'); TORCH = (b0.x + 10, b0.y - b0.h * 0.52)          # her phone, held at the chest
    NIGHT = dict(level=0.26, light=TORCH, r=190, bright=0.9)         # blackout, lit only by Bia's torch
    DARK = dict(level=0.13)                                             # torch off (no light at all)

    def line(ch, key, at):
        audio.append((A + key + '.wav', at, 0, None, 1.0))
        return (ch, key, at, 0.0, L[key])

    def say(ch, key, cam, t, chars=None, gap=0.06, tail=0.06, **kw):
        a = t + gap
        shots.append(dict(t0=t, t1=a + L[key] + tail, set=kw.pop('set', SOFA), cam=cam, trans=kw.pop('trans', 'dissolve'),
                          chars=chars or [ch], talk=[line(ch, key, a)], **kw))
        return shots[-1]['t1']

    CU = lambda c, z=1.8: head(c, 0.80, dy=95, z=z)
    TWO = (480, 1130, 1.0)
    pac = P(0, 'neutral')

    # hook: the TV, 90+4', penalty; Davi on the edge of the sofa (fans and AC humming)
    a = 0.1; cut = a + 1.3
    shots.append(dict(t0=0, t1=cut, card=K + 'tv_ep5.png', trans=None))
    audio.append((A + 'EP5-D01.wav', a, 0, None, 1.0))
    shots.append(dict(t0=cut, t1=a + L['EP5-D01'] + 0.15, set=SOFA, cam=CU(D(6, 'shocked'), 1.7), trans=None, push=0.06,
                      chars=[D(6, 'shocked')], talk=[(D(6, 'shocked'), 'EP5-D01', a, 0, L['EP5-D01'])]))
    t = shots[-1]['t1']
    audio.append((X + 'sfx_fanhum.wav', 0, 0, t + 0.2, 0.35, f'afade=t=out:st={t - 0.1:.2f}:d=0.5'))
    # the power cuts: everything goes off (thunk), the TV dies
    audio.append((X + 'sfx_boxdown.wav', t, 0, None, 0.5))
    shots.append(dict(t0=t, t1=t + 0.9, card=K + 'tv_ep5_off.png', trans=None))
    t += 0.9
    t = say(D(6, 'devastated'), 'EP5-D02', CU(D(6, 'devastated')), t, trans=None, dark=DARK, gap=0.1)
    # Bia turns on her torch: from here the room is lit only by her phone
    audio.append((X + 'sfx_ping.wav', t + 0.05, 0, None, 0.35))
    t = say(B('bored'), 'EP5-B01', TWO, t, chars=[B('bored'), pac, D(6, 'look_left')], dark=NIGHT, gap=0.3)
    t = say(D(6, 'shocked'), 'EP5-D03', CU(D(6, 'shocked')), t, dark=NIGHT)
    t = say(B('suspicious'), 'EP5-B02', CU(B('suspicious')), t, dark=NIGHT)
    t = say(D(6, 'innocent_l'), 'EP5-D04', CU(D(6, 'innocent_l')), t, dark=NIGHT)
    t = say(B('annoyed'), 'EP5-B03', CU(B('annoyed')), t, dark=NIGHT, tail=0.15)
    t = say(D(6, 'nervous'), 'EP5-D05', CU(D(6, 'nervous')), t, dark=NIGHT)
    t = say(B('bored'), 'EP5-B04', CU(B('bored')), t, dark=NIGHT)
    t = say(D(6, 'suspicious'), 'EP5-D06', CU(D(6, 'suspicious')), t, dark=NIGHT)
    t = say(B('smug'), 'EP5-B05', CU(B('smug')), t, dark=NIGHT)
    t = say(D(6, 'shocked'), 'EP5-D07', CU(D(6, 'shocked'), 1.9), t, dark=NIGHT, snap=(0.06 + 0.3, 1.1))
    t = say(B('look_right'), 'EP5-B06', CU(B('look_right')), t, dark=NIGHT, tail=0.15)
    # blame: Davi points (relaxed) at Paçoca, the finger stops short of him; Bia's torch swings onto the dog
    Dp = fit('davi2', 1, 'innocent_l', 830, 1500, 840, 0, shadow=(240, 20), blink='blink')
    Pp = fit('pac', 0, 'unimpressed', 445, 1203, 350, 0, shadow=(240, 26), blink='blink')
    SPOT = dict(level=0.26, light=(Pp.x, Pp.y - Pp.h * 0.5), r=200, bright=0.9, core=False)
    t = say(Dp, 'EP5-D08', TWO, t, chars=[B('look_right'), Pp, Dp], dark=SPOT, tail=0.3)
    # Paçoca's confessional, close in the torchlight; on "Mas sei que o Davi tava fritando pastel..." we SEE it:
    # Davi at 10 pm in boxers with the air fryer basket (lights on, kitchen)
    a = t + 0.2; fb = a + 1.75
    MED = head(P(0, 'neutral'), 0.78, dy=90, z=2.3)
    PSPOT = dict(level=0.26, light=(pac.x, pac.y - pac.h * 0.6), r=230, bright=0.9, core=False)
    shots.append(dict(t0=t, t1=fb, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[P(5, 'unimpressed')],
                      talk=[line(P(5, 'unimpressed'), 'EP5-P01', a)], dark=PSPOT))
    boxers = Char('davi2', 9, 'boxers', 540, 1560, 1080, shadow=(260, 24))
    shots.append(dict(t0=fb, t1=a + L['EP5-P01'] + 0.25, set=KIT, cam=(540, 1090, 1.15), trans='dissolve', push=0.08,
                      chars=[boxers]))
    t = shots[-1]['t1']
    # the neighbour (off-screen, through the window): the penalty is saved; Davi collapses in the dark
    a = t + 0.15
    audio.append((A + 'EP5-J01.wav', a, 0, None, 0.75, 'highpass=f=300,lowpass=f=3500,aecho=0.8:0.6:60:0.25'))
    shots.append(dict(t0=t, t1=a + L['EP5-J01'] + 0.1, set=SOFA, cam=TWO, trans='dissolve',
                      chars=[B('look_right'), P(0, 'smug'), D(5, 'devastated')], dark=NIGHT))
    t = shots[-1]['t1']
    t = say(D(5, 'devastated'), 'EP5-D09', CU(D(5, 'devastated')), t, dark=NIGHT, push=0.05, gap=0.15)
    # Bia's phone dies: the torch goes out mid-word
    t = say(B('shocked'), 'EP5-B07', CU(B('shocked')), t, dark=NIGHT, tail=0.2)
    t = say(D(5, 'pleading_l'), 'EP5-D10', CU(D(5, 'pleading_l')), t, dark=DARK, trans=None, gap=0.3)
    t = say(B('smug'), 'EP5-B08', CU(B('smug')), t, dark=DARK, tail=0.25)
    # still no power (user 2026-12-16: "turn the lights off" in the last two scenes): Paçoca to the viewer, close, in
    # the dark, lit only by a soft pool of moonlight from the window; then the pastel, also in the dark
    MOON = dict(level=0.13, light=(pac.x, pac.y - pac.h * 0.6), r=105, bright=0.55, core=False)
    a = t + 0.3; pas = a + 5.5; end = a + L['EP5-P02']
    PCU = head(P(0, 'neutral'), 0.82, dy=20, z=3.0)
    shots.append(dict(t0=t, t1=pas, set=SOFA, cam=PCU, trans='glide', glide_from=MED, push=0.05,
                      chars=[P(5, 'smug')], talk=[line(P(5, 'smug'), 'EP5-P02', a)], dark=MOON))
    p0 = P(0, 'neutral'); pastel = Char('pac', 9, 'pastel', p0.x, p0.y + 40, p0.h * 1.55, shadow=(220, 24))
    shots.append(dict(t0=pas, t1=end + 2.0, set=SOFA, cam=head(pastel, 0.7, dy=120, z=1.9), trans=None, snap=(0.0, 1.06),
                      push=0.04, chars=[pastel], dark=dict(MOON, light=(pastel.x, pastel.y - pastel.h * 0.55), r=150)))
    t = shots[-1]['t1']
    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, None, 0.12, f'aloop=loop=1:size={60 * 44100},atrim=0:{t:.2f}'))
    for sh in shots:
        if 'card' in sh: continue
        d = sh['t1'] - sh['t0']; o = sh['t0'] % max(0.1, 28.4 - d)
        audio.append(('public/audio/amb/amb_living.wav', sh['t0'], o, o + d, 0.3, 'highpass=f=250:poles=2,highpass=f=250:poles=2'))
    return dict(set=None, shots=shots, audio=audio, bug=K + 'bug.png', fade=1.6, vfade=0.7)
