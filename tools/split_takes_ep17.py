"""Posting nº 17 "A Dieta Começa Hoje" (02/01, 2026-12-21): cut the one-take-per-character ElevenLabs takes
(flow azGNjnycjg8ampaObjxR, 519 credits) into one wav per line. Keys DC-*. Each cut ends 0.15 s after its last word,
but never closer than 0.1 s to the next word of the take. After cutting, check every clip ends quiet.
Voices: Marcão arl1SFcQOI9Y2XIT6S8i, Cláudia mJ1wJlD04FRhuYGA85ME, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep17/<M|C|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep17/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('DC-M01', 'M', 0.00, 4.64, 5.584, 'Cláudia! 2027 é o ano do shape! Hoje começa a dieta!'),
    ('DC-C01', 'C', 0.00, 4.027, 4.72, 'Você falou isso em 2025. E em 2026.'),
    ('DC-M02', 'M', 5.584, 7.92, 8.928, 'Dessa vez é diferente. Comprei até roupa.'),
    ('DC-C02', 'C', 4.72, 6.08, 7.04, 'Então sobe na balança.'),
    ('DC-M03', 'M', 8.928, 11.92, 12.704, 'Essa balança tá descalibrada. Ela pesa a alma junto.'),
    ('DC-C03', 'C', 7.04, 10.187, 10.92, 'E o pernil que sobrou do Natal? Sumiu da geladeira.'),
    ('DC-M04', 'M', 12.704, 15.80, 16.24, 'Foi o Paçoca! Ele come escondido de madrugada!'),
    ('DC-P01', 'P', 0.00, 8.88, 9.92, 'Eu durmo às dez! Às três da manhã ele foi até a geladeira de pijama e comeu o pernil inteiro. De pé! Com a luz da geladeira de abajur!'),
    ('DC-C04', 'C', 10.92, 16.84, 17.184, 'Meu relógio registrou: três da manhã, quatro mil passos. Da cama até a geladeira.'),
    ('DC-M05', 'M', 16.24, 18.24, 18.64, 'Viu? Já comecei o cardio!'),
    ('DC-C05', 'C', 17.184, 19.76, 20.432, 'E as três academias que você paga e nunca foi?'),
    ('DC-M06', 'M', 18.64, 20.96, 21.68, 'Porra, Cláudia! Eu tô apoiando o comércio!'),
    ('DC-C06', 'C', 20.432, 22.88, 23.36, 'Então amanhã você vai. Às seis.'),
    ('DC-M07', 'M', 21.68, 22.56, 23.344, 'Seis da tarde?'),
    ('DC-C07', 'C', 23.36, 24.80, None, 'Da manhã, Marcão.'),
    ('DC-M08', 'M', 23.344, 24.32, None, 'Caralho.'),
    ('DC-P02', 'P', 9.92, 20.16, None, 'Dois de janeiro: o Marcão já tem três academias, quatro mil passos e zero pernil! Eu? Eu vou junto na academia. Alguém tem que comer a barrinha de proteína!'),
]
BLEEPS = [('DC-M06', 0.02, 0.42), ('DC-M08', 0.0, 0.70)]   # "Porra"; "Caralho" = the whole clip (read off the clips' loudness)
if __name__ == '__main__':
    texts = json.load(open('src/text_pacoca.json'))
    for key, take, a, b, nxt, text in CUTS:
        src = T + take + '.mp3'; a = max(0.0, a - 0.1)
        end = b + 0.15 if nxt is None else min(b + 0.15, nxt - 0.1)
        for d in ('public/audio/pacoca', 'public/audio/pacoca_raw'):
            af = 'atempo=1.06,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{end:.3f}', '-i', src, '-af', af, '-ac', '1', '-ar', '44100', f'{d}/{key}.wav'], check=True)
        texts[key] = text
        print(key, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'public/audio/pacoca/{key}.wav'], capture_output=True, text=True).stdout.strip())
    json.dump(texts, open('src/text_pacoca.json', 'w'), ensure_ascii=False, indent=1)
    for k, a, b in BLEEPS:
        subprocess.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)
