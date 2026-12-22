"""Posting nº 20 "Ensaio do Bloco" (05/01, 2026-12-22): cut the one-take-per-character ElevenLabs takes
(flow F58ViWd49fkS55mjVdKQ, 482 credits) into one wav per line. Keys EB-*. Each cut ends 0.15 s after its last word,
but never closer than 0.1 s to the next word of the take. After cutting, check every clip ends quiet.
Voices: Marcão arl1SFcQOI9Y2XIT6S8i, Cláudia mJ1wJlD04FRhuYGA85ME, Jorge 9fx5ISJzAHjYq5OapCRc, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep20/<M|J|C|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep20/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('EB-M01', 'M', 0.00, 3.36, 4.16, 'Jorge, mais forte! O bloco sai em três semanas!'),
    ('EB-J01', 'J', 0.00, 4.08, 5.20, 'Segura o ritmo, Marcão! Isso é Carnaval de verdade!'),
    ('EB-C01', 'C', 0.00, 3.52, 4.464, 'Marcão! É meia-noite! Que barulheira é essa?'),
    ('EB-M02', 'M', 4.16, 7.76, 8.272, 'Ensaio, amor. O Bloco do Cachorro Louco precisa de mim.'),
    ('EB-C02', 'C', 4.464, 8.80, 9.344, 'Vocês têm sessenta anos. E um surdo. Na sala.'),
    ('EB-J02', 'J', 5.20, 9.72, 10.32, 'Cláudia, Carnaval não tem idade. Tem decibel.'),
    ('EB-C03', 'C', 9.344, 12.12, 12.784, 'O vizinho do trezentos e dois chamou a polícia.'),
    ('EB-M03', 'M', 8.272, 10.16, 10.80, 'Polícia? Pra um ensaio cultural?!'),
    ('EB-J03', 'J', 10.32, 12.88, None, 'Eu vou ali... comprar pão.'),
    ('EB-C04', 'C', 12.784, 14.84, 15.344, 'Pão à meia-noite, Jorge?!'),
    ('EB-C05', 'C', 15.344, 17.96, 18.48, 'E agora? Quem vai explicar pro policial?'),
    ('EB-M04', 'M', 10.80, 13.68, 14.24, 'Foi o Paçoca! Ele latiu no ritmo a noite toda!'),
    ('EB-P01', 'P', 0.00, 7.76, 8.80, 'Eu tava dormindo! O Jorge trouxe um apito e uma cuíca... e o Marcão cantou o samba-enredo três vezes. Desafinado!'),
    ('EB-C06', 'C', 18.48, 22.08, 22.624, 'Uma cuíca, Marcão?! Puta que pariu!'),
    ('EB-M05', 'M', 14.24, 15.84, 16.336, 'A cuíca é do Jorge!'),
    ('EB-C07', 'C', 22.624, 25.64, 26.144, 'O Jorge foi comprar pão. A multa é sua.'),
    ('EB-M06', 'M', 16.336, 17.92, None, 'Porra... e o bloco?'),
    ('EB-C08', 'C', 26.144, 28.48, None, 'O bloco vai sair. Sem você.'),
    ('EB-P02', 'P', 8.80, 15.68, None, 'Um surdo, uma cuíca e uma multa. Esse é o Carnaval do Marcão! Eu? Eu já tenho fantasia!'),
]
BLEEPS = [('EB-C06', 1.80, 3.08), ('EB-M06', 0.0, 0.50)]   # "Puta que pariu"; "Porra" (read off the clips' loudness)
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
