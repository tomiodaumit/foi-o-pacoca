"""Posting nº 13 "Bolão": cut the one-take-per-character ElevenLabs takes (flow N2OGG1SWqpRnPK71DO8R, 545 credits,
2026-12-19) into one wav per line. Keys P13-*. Each cut ends 0.15 s after its last word, but never closer than 0.1 s
to the next word of the take (nº 11's B08 caught the start of the next line).
Voices: Cláudia mJ1wJlD04FRhuYGA85ME, Davi x2FgrcF9HBMCnJ36n4G6, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep13/<Claudia|Davi|Pacoca>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep13/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('P13-C01', 'Claudia', 0.00, 3.52, 5.20, 'Davi! Cadê o comprovante do bolão? Hoje é o sorteio!'),
    ('P13-D01', 'Davi', 0.00, 3.56, 4.32, 'Tá comigo, mãe. Tá seguro. Seguríssimo.'),
    ('P13-C02', 'Claudia', 5.20, 10.08, 11.20, 'Dez pessoas da família botaram cinquenta reais. Quinhentos reais, Davi.'),
    ('P13-D02', 'Davi', 4.32, 9.28, 10.06, 'Relaxa. Escolhi os números com carinho: o aniversário de todo mundo.'),
    ('P13-C03', 'Claudia', 11.20, 12.10, 13.40, 'Menos o meu, né?'),
    ('P13-D03', 'Davi', 10.06, 12.60, 13.20, 'O seu também. Mais ou menos.'),
    ('P13-C04', 'Claudia', 13.40, 18.88, 19.97, 'Quatro... onze... dezenove... Davi! São os nossos números!'),
    ('P13-D04', 'Davi', 13.20, 17.08, 17.94, 'São? São! A gente ganhou! A gente tá rico!'),
    ('P13-C05', 'Claudia', 19.97, 22.20, 22.86, 'Me dá o comprovante. Agora.'),
    ('P13-D05', 'Davi', 17.94, 21.60, 22.58, 'Então... o comprovante... tecnicamente...'),
    ('P13-C06', 'Claudia', 22.86, 24.40, 25.50, 'Tecnicamente o quê, Davi?'),
    ('P13-D06', 'Davi', 22.58, 24.40, 25.63, 'Foi o Paçoca! Ele comeu!'),
    ('P13-P01', 'Pacoca', 0.00, 7.387, 8.96, 'Eu comi um papel, sim! Era o recibo do BetZão! Ele apostou os quinhentos reais do bolão e perdeu em dez minutos!'),
    ('P13-C07', 'Claudia', 25.50, 29.20, 30.30, 'Puta que pariu, Davi! Quinhentos reais no BetZão?!'),
    ('P13-D07', 'Davi', 25.63, 28.80, None, 'Calma, mãe! O aplicativo disse que eu tava quase ganhando!'),
    ('P13-C08', 'Claudia', 30.30, 32.96, None, 'Quase ganhando a gente tava agora, seu merda!'),
    ('P13-P02', 'Pacoca', 8.96, 18.24, None, 'Agora o Davi vai passar o Réveillon lavando louça pra dez pessoas! Eu? Eu fico do lado da mesa. Esperando cair um pernil!'),
]
BLEEPS = [('P13-C07', 0.02, 1.10), ('P13-C08', 1.84, 2.48)]   # "Puta que pariu", "merda": read off the clips' loudness (20 ms frames)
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
