"""Ep. 1 "O Pudim Sumiu", format v4 (Paçoca + Vovó Dirce + Davi). Shot list = script doc YDRSymoVE4WBgtNjaboC8D.
Voice lines: public/audio/pacoca/EP1-*.wav (tools/split_takes.py), lip sync src/visemes.json (visemes_pt.py).
render: python3 tools/scene.py ep1_v4 "out/Foi o Pacoca Ep1 O Pudim Sumiu.mp4" """
import subprocess
from scene import Char

A = 'public/audio/pacoca/'; P = 'public/audio/plateia/'; S = 'public/kit3/src/'; K = 'public/kit3/cards/'


def dur(key):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0',
                                 A + key + '.wav'], capture_output=True, text=True).stdout)


def scene():
    KIT, SOFA = S + 'set_kitchen.png', S + 'set_sofa.png'
    # ---- staging (world px on the 944x1680 vertical sets)
    # kitchen: Dirce on the floor in front of the open fridge (fridge door x 0-435, plate on the shelf at ~(290,585))
    d_fridge = Char('dirce', 0, 'shocked', 545, 1160, 800, shadow=(290, 26))   # right beside the open fridge door
    # sofa: Davi sits on the middle cushion (seat top ~1185), legs dangle; Dirce stands on the floor in front-left,
    # so Davi's pointing arm (pose 0) is hidden behind her until she leaves the shot; Paçoca lies on the floor far left
    DV = (760, 1395, 640)       # right cushion
    davi_inn = Char('davi', 2, 'innocent', *DV, shadow=(240, 22))      # pose 2: hands on knees (no pointing)
    davi_shk = Char('davi', 0, 'shocked', *DV, shadow=(240, 22))
    DS = (250, 1665, 1010)      # standing on the left, clear of Davi
    d_neu = Char('dirce', 0, 'neutral', *DS, shadow=(340, 32))
    d_sus = Char('dirce', 0, 'suspicious', *DS, shadow=(340, 32))
    d_shk = Char('dirce', 0, 'shocked', *DS, shadow=(340, 32))
    PL = (505, 1660, 330)       # lying on the floor at the front, between them
    pac_lie = Char('pac', 2, 'unimpressed', *PL, shadow=(260, 26))
    # Paçoca's confessional: alone, sitting on the middle cushion
    pac_c = Char('pac', 0, 'neutral', 472, 1203, 400, shadow=(260, 26))
    pac_c_un = Char('pac', 0, 'unimpressed', 472, 1203, 400, shadow=(260, 26))
    pac_c_sm = Char('pac', 0, 'smug', 472, 1203, 400, shadow=(260, 26))
    # reveal: a whole drawn scene (Canva MAHdt4IZFH4): Davi beside the open fridge, fork in his mouth, cheeks full
    EAT = S + 'scene_davi_eating.png'
    # button: Dirce sits on the right cushion and holds a biscuit out to Paçoca on the left cushion
    DSX, DSY, DSH = 575, 1330, 690   # biscuit lands just in front of Paçoca's snout
    d_sit = Char('dirce', 2, 'smug', DSX, DSY, DSH, shadow=(300, 26))      # pose 2: offering a biscuit frame-left
    pac_b = Char('pac', 0, 'unimpressed', 262, 1203, 400, shadow=(260, 26))

    def head(c, f=0.86, dx=0, dy=0, z=2.0):
        x, y = c.head_world(f); return (x + dx, y + dy, z)

    L = {k: dur(k) for k in ['EP1-D01', 'EP1-D02', 'EP1-V03', 'EP1-D04', 'EP1-V05', 'EP1-D06', 'EP1-P07', 'EP1-P08', 'EP1-D09', 'EP1-P10']}
    shots, audio, t = [], [], 0.0

    def line(ch, key, at):
        audio.append((A + key + '.wav', at, 0, None, 1.0))
        return (ch, key, at, 0.0, L[key])

    # 1 hook: kitchen, Dirce finds the empty plate. Snap zoom on "MEU"
    a = 0.25; shots.append(dict(t0=0, t1=a + L['EP1-D01'] + 0.5, set=KIT, cam=(420, 820, 1.25), push=0.06,
                                snap=(a + 1.45, 1.18), chars=[d_fridge], talk=[line(d_fridge, 'EP1-D01', a)]))
    audio.append((P + 'gasp.wav', a + L['EP1-D01'] + 0.05, 0, None, 0.45))
    t = shots[-1]['t1']
    # 2 title sting
    shots.append(dict(t0=t, t1=t + 1.6, card=K + 'title_ep1.png', trans='dissolve')); audio.append((P + 'sting.wav', t, 0, None, 0.6))
    t += 1.6
    # 3 sofa two-shot: Dirce asks sweetly
    a = t + 0.25
    shots.append(dict(t0=t, t1=a + L['EP1-D02'] + 0.25, set=SOFA, cam=(472, 880, 1.05), trans='dissolve',
                      chars=[pac_lie, davi_inn, d_neu], talk=[line(d_neu, 'EP1-D02', a)]))
    t = shots[-1]['t1']
    # 4 Davi over Dirce's shoulder: "Que pudim, vó? Aquele com calda? Não vi não."
    a = t + 0.2
    shots.append(dict(t0=t, t1=a + L['EP1-V03'] + 0.2, set=SOFA, cam=head(davi_inn, 0.80, dx=-70, dy=150, z=1.9), trans='dissolve',
                      chars=[davi_inn, d_neu], talk=[line(davi_inn, 'EP1-V03', a)]))
    t = shots[-1]['t1']
    # 5 Dirce close-up: "Eu não falei que tinha calda." snap on "calda"
    a = t + 0.25
    shots.append(dict(t0=t, t1=a + L['EP1-D04'] + 0.9, set=SOFA, cam=head(d_sus, 0.84, dy=70, z=2.1), trans='dissolve',
                      snap=(0.25 + L['EP1-D04'] - 0.75, 1.15), chars=[d_sus], talk=[line(d_sus, 'EP1-D04', a)]))
    audio.append((P + 'ooh.wav', a + L['EP1-D04'] + 0.05, 0, None, 0.45))
    t = shots[-1]['t1']
    # 6 Davi panics and points at the dog (Dirce out of this shot so the arm shows; it points frame-left at Paçoca)
    a = t + 0.15
    shots.append(dict(t0=t, t1=a + L['EP1-V05'] + 0.1, set=SOFA, cam=(640, 1080, 1.45), trans='dissolve',
                      chars=[davi_shk], talk=[line(davi_shk, 'EP1-V05', a)]))
    t = shots[-1]['t1']
    # 7 Dirce: "PAÇOCA!"
    a = t + 0.1
    shots.append(dict(t0=t, t1=a + L['EP1-D06'] + 0.15, set=SOFA, cam=head(d_shk, 0.84, dy=80, z=2.2), trans='dissolve',
                      snap=(0.15, 1.15), chars=[d_shk], talk=[line(d_shk, 'EP1-D06', a)]))
    t = shots[-1]['t1']
    # 8 Paçoca on the floor, unimpressed (reaction, no line)
    shots.append(dict(t0=t, t1=t + 1.7, set=SOFA, cam=head(pac_lie, 0.6, dx=110, dy=40, z=2.4), trans='dissolve', chars=[pac_lie]))
    audio.append((P + 'laugh_small.wav', t + 0.25, 0, None, 0.5))
    t += 1.7
    # 9 Paçoca's confessional (name tag), two framings with a glide
    a = t + 0.35; split = a + 2.75           # cut after "Eu não abro geladeira" (take C pause at ~2.6-3.9 s)
    MED = head(pac_c, 0.7, dy=170, z=1.55); CU = head(pac_c, 0.78, dy=60, z=2.3)
    talk = line(pac_c, 'EP1-P07', a)
    shots.append(dict(t0=t, t1=split, set=SOFA, cam=MED, trans='dissolve', push=0.05, chars=[pac_c], talk=[talk],
                      overlay=(K + 'tag_pacoca.png', 0.3, split - t - 0.4)))
    audio.append((P + 'laugh_small.wav', a + 2.62, 0, None, 0.45))
    shots.append(dict(t0=split, t1=a + L['EP1-P07'] + 0.85, set=SOFA, cam=CU, trans='glide', glide_from=MED, push=0.04,
                      chars=[pac_c_un], talk=[(pac_c_un, 'EP1-P07', a, 0, L['EP1-P07'])]))
    audio.append((P + 'laugh_small.wav', a + L['EP1-P07'] + 0.05, 0, None, 0.55))
    t = shots[-1]['t1']
    # 10 reveal: Davi at the fridge licking the fork, freezes
    shots.append(dict(t0=t, t1=t + 2.6, set=EAT, cam=(440, 820, 1.3), trans='dissolve', push=0.08,
                      snap=(1.2, 1.18), chars=[]))
    audio.append(('public/audio/sfx/sfx_lick.wav', t + 0.1, 0, 1.0, 0.5))
    audio.append((P + 'gasp.wav', t + 1.2, 0, None, 0.5))
    t += 2.6
    # 11 Paçoca: "Foi o Davi."
    a = t + 0.4
    shots.append(dict(t0=t, t1=a + L['EP1-P08'] + 1.3, set=SOFA, cam=CU, trans='dissolve', push=0.05,
                      chars=[pac_c_sm], talk=[line(pac_c_sm, 'EP1-P08', a)]))
    audio.append((P + 'laugh_big.wav', a + L['EP1-P08'] + 0.05, 0, None, 0.55))
    t = shots[-1]['t1']
    # 12 button: Dirce sits next to Paçoca, all sweet again
    a = t + 0.3
    shots.append(dict(t0=t, t1=a + L['EP1-D09'] + 0.3, set=SOFA, cam=(450, 1030, 1.2), trans='dissolve',
                      chars=[pac_b, d_sit], talk=[line(d_sit, 'EP1-D09', a)]))
    audio.append((P + 'aww.wav', a + L['EP1-D09'] - 0.3, 0, None, 0.35))
    t = shots[-1]['t1']
    # 13 Paçoca: "Eu queria era o pudim."
    a = t + 0.45
    shots.append(dict(t0=t, t1=a + L['EP1-P10'] + 2.2, set=SOFA, cam=head(pac_b, 0.78, dy=60, z=2.4), trans='dissolve', push=0.04,
                      chars=[pac_b, d_sit], talk=[line(pac_b, 'EP1-P10', a)]))
    audio.append((P + 'laugh_big.wav', a + L['EP1-P10'] + 0.05, 0, None, 0.6))
    audio.append((P + 'applause.wav', a + L['EP1-P10'] + 0.9, 0, None, 0.45))
    t = shots[-1]['t1']
    # 14 end card
    shots.append(dict(t0=t, t1=t + 2.6, card=K + 'end.png', trans='dissolve')); t += 2.6
    # beds: music all through, room tone per set
    audio.append(('public/audio/music/music_pacoca.wav', 0, 0, t, 0.11))
    for sh in shots:
        if 'set' in sh:
            amb = 'amb_kitchen.wav' if sh['set'] in (KIT, EAT) else 'amb_living.wav'
            audio.append(('public/audio/amb/' + amb, sh['t0'], 0, sh['t1'] - sh['t0'], 0.3))
    return dict(set=None, shots=shots, audio=audio)
