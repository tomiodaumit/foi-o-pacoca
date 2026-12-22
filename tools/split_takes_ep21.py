"""Posting nº 21 "O Churrasco do Jorge" (06/01, 2026-12-22): cut the one-take-per-character ElevenLabs takes
(flow VZy7UyFKNK8EWTRNesRa, 564 credits) into one wav per line. Keys CJ-*. Each cut ends 0.15 s after its last word,
but never closer than 0.1 s to the next word of the take. After cutting, check every clip ends quiet.
Voices: Marcão arl1SFcQOI9Y2XIT6S8i, Cláudia mJ1wJlD04FRhuYGA85ME, Jorge 9fx5ISJzAHjYq5OapCRc, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep21/<J|M|D|N|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep21/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('CJ-J01', 'J', 0.00, 7.12, 8.24, 'Senhores, hoje vocês vão comer a melhor picanha do Rio de Janeiro! Mestre Jorge na brasa!'),
    ('CJ-M01', 'M', 0.00, 2.88, 3.92, 'Jorge, da última vez você queimou até o carvão.'),
    ('CJ-J02', 'J', 8.24, 11.12, 11.664, 'Aquilo foi técnica. Selagem.'),
    ('CJ-D01', 'D', 0.00, 4.64, 5.184, 'Tio, já tem duas horas. Eu tô com o pé na piscina desde meio-dia.'),
    ('CJ-J03', 'J', 11.664, 18.64, 19.20, 'Picanha uruguaia! Cento e oitenta reais! Olha essa capa de gordura. Isso é arte!'),
    ('CJ-D02', 'D', 5.184, 8.80, 8.933, 'Tio... a etiqueta diz vinte e nove e noventa.'),
    ('CJ-J04', 'J', 19.20, 20.48, 21.344, 'É o preço da fatia.'),
    ('CJ-M02', 'M', 3.92, 5.76, 6.464, 'Jorge... cadê a picanha?'),
    ('CJ-J05', 'J', 21.344, 26.24, 27.227, 'Tava aqui agorinha! Foi o Paçoca! Olha a cara dele de quem comeu picanha!'),
    ('CJ-P01', 'P', 0.00, 8.48, 9.584, 'Ele derrubou a picanha no chão. Esperou cinco segundos... cinco minutos. Aí lavou na piscina. Com o pé do Davi dentro!'),
    ('CJ-D03', 'D', 8.933, 12.08, 12.752, 'Na minha piscina?! Eu tô de molho ali desde meio-dia!'),
    ('CJ-M03', 'M', 6.464, 8.40, 9.18, 'E cadê a picanha agora, Jorge?'),
    ('CJ-J06', 'J', 27.227, 28.76, 29.264, 'Eu servi pra Neide.'),
    ('CJ-N01', 'N', 0.00, 6.56, 7.52, 'Jorge! A melhor picanha da minha vida! Tem um gostinho diferente... qual é o segredo?'),
    ('CJ-J07', 'J', 29.264, 30.72, None, 'Tempero da casa.'),
    ('CJ-D04', 'D', 12.752, 14.40, None, 'Tempero do meu pé, porra!'),
    ('CJ-N02', 'N', 7.52, 9.76, None, 'Hum! Me passa a receita!'),
    ('CJ-M04', 'M', 9.18, 11.12, None, 'Puta que pariu, Jorge.'),
    ('CJ-P02', 'P', 9.584, 18.08, None, 'Picanha de vinte e nove e noventa, lavada no chulé do Davi, e a Neide quer a receita. Eu? Eu fiquei com a linguiça. Essa ninguém lavou!'),
]
BLEEPS = [('CJ-D04', 1.02, 1.50), ('CJ-M04', 0.30, 0.95)]   # "porra"; "Puta que pariu" (read off the clips' loudness)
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
