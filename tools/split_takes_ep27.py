"""nº 27 "Visita da Sogra" (12/01, 2027-01-02): cut the one-take-per-character ElevenLabs takes
(flow OhRSj4VvPoimLpraHQXP, 1,581 credits: no more MCP discount) into one wav per line. Keys VS-*. Cuts sit in the middle of
the real silence between lines, every clip fades out.
Voices: Marcão arl1SFcQOI9Y2XIT6S8i, Cláudia mJ1wJlD04FRhuYGA85ME, Dirce kNPyVEItoqV4oiKPzP6t, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep27/<M|C|D|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep27/'
# key, take, cut start, cut end (both in the take), text
CUTS = [
    ('VS-M01', 'M', 0.000, 3.800, 'Cláudia, a mamãe chega hoje! Duas semanas aqui em casa!'),
    ('VS-C01', 'C', 0.000, 4.940, 'Duas semanas... Que maravilha, amor. Que... maravilha.'),
    ('VS-M02', 'M', 4.260, 7.220, 'Ela vem de ônibus de Juiz de Fora. Chega às seis.'),
    ('VS-C02', 'C', 5.300, 8.540, 'Que pena se acontecesse alguma coisa com a passagem, né?'),
    ('VS-M03', 'M', 7.780, 11.260, '...Passagem cancelada?! Quem cancelou a passagem da minha mãe?'),
    ('VS-C03', 'C', 8.820, 12.880, 'Nossa! Que absurdo. Essas empresas de ônibus...'),
    ('VS-M04', 'M', 11.600, 15.380, 'Cancelada às duas da manhã. Pelo SEU celular, Cláudia.'),
    ('VS-C04', 'C', 13.160, 16.320, 'Foi o Paçoca! Ele dormiu em cima do meu celular!'),
    ('VS-P01', 'P', 0.000, 12.700, 'Eu dormi no tapete! A Cláudia cancelou a passagem às duas da manhã e, com o reembolso, marcou um dia inteiro no spa. Massagem, unha e escova! Ela chamou de... Dia sem sogra!'),
    ('VS-M05', 'M', 15.660, 17.160, 'Dia sem sogra?!'),
    ('VS-C05', 'C', 16.580, 19.940, 'Amor, sua mãe disse que o meu pavê parece cimento!'),
    ('VS-D01', 'D', 0.000, 5.100, 'Surpresa! Cancelaram minha passagem, mas o Jorge me trouxe de carro!'),
    ('VS-C06', 'C', 20.140, 22.620, '...Que surpresa boa, Dona Dirce.'),
    ('VS-D02', 'D', 5.460, 9.020, 'E como eu perdi a volta também, vou ficar um mês!'),
    ('VS-C07', 'C', 22.740, 24.700, 'Um mês?! Porra...'),
    ('VS-D03', 'D', 9.440, 13.220, 'O que foi, Cláudia? Puta merda, ainda fazendo aquele pavê?'),
    ('VS-M06', 'M', 17.440, 21.120, 'Mãe, a Cláudia marcou um spa pra vocês duas amanhã!'),
    ('VS-C08', 'C', 25.040, 26.320, '...Pra nós duas.'),
    ('VS-D04', 'D', 13.620, 17.360, 'Ai, que nora boa! Vou contar pro grupo da família.'),
    ('VS-P02', 'P', 13.440, 19.120, 'Eu? Eu durmo no pé da cama da Dona Dirce. Ela ronca... mas dá bife escondido!'),
]
BLEEPS = [('VS-C07', 1.15, 1.72), ('VS-D03', 1.29, 2.02)]   # Cláudia "Porra"; Dirce "Puta merda" (read off the clips' loudness)
if __name__ == '__main__':
    texts = json.load(open('src/text_pacoca.json'))
    for key, take, a, end, text in CUTS:
        src = T + take + '.mp3'
        for d in ('public/audio/pacoca', 'public/audio/pacoca_raw'):
            af = 'atempo=1.06,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,afade=t=in:d=0.12,areverse'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{end:.3f}', '-i', src, '-af', af, '-ac', '1', '-ar', '44100', f'{d}/{key}.wav'], check=True)
        texts[key] = text
        print(key, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'public/audio/pacoca/{key}.wav'], capture_output=True, text=True).stdout.strip())
    json.dump(texts, open('src/text_pacoca.json', 'w'), ensure_ascii=False, indent=1)
    for k, a, b in [x for x in BLEEPS if x[2] > 0]:
        subprocess.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)
