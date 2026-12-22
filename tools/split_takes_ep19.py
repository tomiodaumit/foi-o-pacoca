"""Posting nº 19 "Férias em Cabo Frio" (04/01, 2026-12-22): cut the one-take-per-character ElevenLabs takes
(flow waRkuxqZ7D1TxCV9SYKN, 426 credits) into one wav per line. Keys FC-*. Each cut ends 0.15 s after its last word,
but never closer than 0.1 s to the next word of the take. After cutting, check every clip ends quiet.
Voices: Davi x2FgrcF9HBMCnJ36n4G6, Bia S3QfEthxt8rXchPWLdcC, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep19/<D|B|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep19/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('FC-D01', 'D', 0.00, 5.52, 6.304, 'Chegamos! Cabo Frio, família! Casa pé na areia, piscina, vista pro mar!'),
    ('FC-B01', 'B', 0.00, 2.00, 3.008, 'Davi... cadê a casa?'),
    ('FC-D02', 'D', 6.304, 8.16, 8.56, 'Tá aqui. A gente tá nela.'),
    ('FC-B02', 'B', 3.008, 5.44, 6.16, 'Isso é uma barraca. Numa laje.'),
    ('FC-D03', 'D', 8.56, 11.12, 11.52, 'Barraca premium! Tem até vista.'),
    ('FC-B03', 'B', 6.16, 8.40, 9.024, 'Vista pra caixa d\'água do vizinho, Davi!'),
    ('FC-D04', 'D', 11.52, 14.72, 15.104, 'No anúncio tava escrito vista privilegiada.'),
    ('FC-B04', 'B', 9.024, 9.76, 10.464, 'E a piscina?'),
    ('FC-D05', 'D', 15.104, 16.48, 16.864, 'É aquela bacia ali.'),
    ('FC-B05', 'B', 10.464, 14.20, 14.544, 'Trinta e nove reais por noite. Você não achou estranho?'),
    ('FC-D06', 'D', 16.864, 17.96, 18.32, 'Achei promoção!'),
    ('FC-B06', 'B', 14.544, 16.20, 16.544, 'Quem reservou essa porra?'),
    ('FC-D07', 'D', 18.32, 21.64, 22.00, 'Foi o Paçoca! Ele pisou no celular e clicou no anúncio!'),
    ('FC-P01', 'P', 0.00, 6.28, 6.864, 'Ele reservou às três da manhã, no escuro, procurando o mais barato! Nem leu os comentários!'),
    ('FC-B07', 'B', 16.544, 18.36, 18.78, 'E onde é que a gente vai tomar banho?'),
    ('FC-D08', 'D', 22.00, 23.92, None, 'O dono falou que tem uma mangueira.'),
    ('FC-B08', 'B', 18.78, 20.80, None, 'Puta que pariu, Davi.'),
    ('FC-P02', 'P', 6.864, 13.68, None, 'Trinta e nove reais, uma barraca e uma mangueira. Esse é o Davi! Eu? Eu achei a piscina!'),
]
BLEEPS = [('FC-B06', 0.94, 1.42), ('FC-B08', 0.0, 1.19)]   # "porra"; "Puta que pariu" (read off the clips' loudness)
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
