"""Posting nº 22 "A Academia do Davi" (07/01, 2026-12-22): cut the one-take-per-character ElevenLabs takes
(flow aGRw6XkTbzPMSsWhnrJn, 520 credits) into one wav per line. Keys AD-*. Each cut ends 0.15 s after its last word,
but never closer than 0.1 s to the next word of the take. After cutting, check every clip ends quiet.
Voices: Davi x2FgrcF9HBMCnJ36n4G6, Cláudia mJ1wJlD04FRhuYGA85ME, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75, f0 225 Hz).
Takes in /home/claude/takes_ep22/<D|C|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep22/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('AD-D01', 'D', 0.00, 3.28, 3.84, 'Dia trinta de academia! Olha o shape, mãe!'),
    ('AD-C01', 'C', 0.00, 3.20, 3.968, 'Trinta dias, Davi? Você tá igualzinho.'),
    ('AD-D02', 'D', 3.84, 5.84, 6.544, 'É shape seco. Por dentro.'),
    ('AD-C02', 'C', 3.968, 6.80, 7.44, 'Por dentro? Você engordou quatro quilos!'),
    ('AD-D03', 'D', 6.544, 8.92, 9.344, 'É músculo! Músculo pesa mais.'),
    ('AD-C03', 'C', 7.44, 9.92, 10.24, 'Músculo com cheiro de pastel de queijo?'),
    ('AD-C04', 'C', 10.24, 14.40, 14.70, 'Puta merda! Trezentos e doze reais de pastel, Davi!'),
    ('AD-D04', 'D', 9.344, 12.40, 12.91, 'Mãe... isso não fui eu. Foi o Paçoca!'),
    ('AD-P01', 'P', 0.00, 16.56, 17.44, 'Eu nem tenho cartão! Mas sei onde ele treina. A academia fica de um lado da rua, a pastelaria do outro. Ele tira foto na porta da academia... e atravessa! Pastel de carne, pastel de queijo e um caldo de cana. Todo dia! Ele chama de cardio: atravessar a rua!'),
    ('AD-D05', 'D', 12.91, 15.72, 16.14, 'Pastel é proteína, porra! Tem carne dentro!'),
    ('AD-C05', 'C', 14.70, 15.88, 16.14, 'E o caldo de cana?'),
    ('AD-D06', 'D', 16.14, 17.00, 17.34, 'Pré-treino.'),
    ('AD-C06', 'C', 16.14, 18.16, 18.46, 'Pré-treino de quê, se você não treina?'),
    ('AD-D07', 'D', 17.34, 19.76, 20.16, 'E você, mãe? Academia toda terça, né?'),
    ('AD-C07', 'C', 18.46, 19.64, 19.88, 'Treino de perna.'),
    ('AD-D08', 'D', 20.16, 22.12, 22.46, 'A academia fecha na terça.'),
    ('AD-C08', 'C', 19.88, 20.84, 21.12, 'Pra limpeza.'),
    ('AD-C09', 'C', 21.12, 23.60, None, 'Tá bom. Ninguém conta pro seu pai.'),
    ('AD-D09', 'D', 22.46, 23.20, None, 'Fechado.'),
    ('AD-P02', 'P', 17.44, 22.80, None, 'Eu? Eu fico com os pastéis que caem no chão! Também tô de shape seco. Por dentro!'),
]
BLEEPS = [('AD-C04', 0.04, 1.22), ('AD-D05', 0.98, 1.34)]   # "Puta merda"; "porra" (read off the clips' loudness)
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
    for k, a, b in [x for x in BLEEPS if x[2] > 0]:
        subprocess.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)
