"""Posting nº 14 "Camisa da Sorte": cut the one-take-per-character ElevenLabs takes (flow 9rndRQQ1V1EkFTg0i5FF, 528 credits,
2026-12-19) into one wav per line. Keys P14-*. Each cut ends 0.15 s after its last word, but never closer than 0.1 s
to the next word of the take (nº 11's B08 caught the start of the next line).
Voices: Cláudia mJ1wJlD04FRhuYGA85ME, Marcão arl1SFcQOI9Y2XIT6S8i, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep14/<Claudia|Marcao|Pacoca>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep14/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('P14-C01', 'Claudia', 0.00, 4.24, 5.92, 'Marcão, essa camisa tá ficando de pé sozinha. Me dá que eu vou lavar.'),
    ('P14-M01', 'Marcao', 0.00, 4.48, 5.76, 'Nem pensar! É a camisa da sorte. Não lavo desde o último título.'),
    ('P14-C02', 'Claudia', 5.92, 10.24, 11.84, 'Desde o último título? Marcão, isso faz seis anos!'),
    ('P14-M02', 'Marcao', 5.76, 8.40, 9.60, 'Lavar tira a sorte, amor. Todo mundo sabe.'),
    ('P14-C03', 'Claudia', 11.84, 14.32, 15.44, 'Ela tem cheiro de cebola com gol perdido.'),
    ('P14-M03', 'Marcao', 9.60, 10.88, 11.89, 'Cheiro de vitória.'),
    ('P14-M04', 'Marcao', 11.89, 15.20, 15.92, 'Cláudia! Cadê a minha camisa? O jogo começa em dez minutos!'),
    ('P14-C04', 'Claudia', 15.44, 17.44, 18.70, 'Sei lá, Marcão. Usa outra.'),
    ('P14-M05', 'Marcao', 15.92, 18.00, 19.14, 'Outra?! Outra não tem sorte!'),
    ('P14-M06', 'Marcao', 19.14, 22.88, 23.74, 'Caralho! Quatro a zero! Sem a camisa, quatro a zero!'),
    ('P14-C05', 'Claudia', 18.70, 20.88, 22.08, 'Talvez o time seja só ruim, Marcão.'),
    ('P14-M07', 'Marcao', 23.74, 24.80, 25.58, 'Quem pegou a minha camisa?'),
    ('P14-M08', 'Marcao', 25.58, 26.56, 27.47, 'Foi o Paçoca!'),
    ('P14-P01', 'Pacoca', 0.00, 8.80, 10.43, 'Peguei sim! Tava no varal, cheirando amaciante! A Cláudia lavou escondido! Eu só devolvi o cheiro de sorte: rolei nela na lama do quintal!'),
    ('P14-C06', 'Claudia', 22.08, 24.48, None, 'Lavei sim. E lavo de novo.'),
    ('P14-M09', 'Marcao', 27.47, 30.88, None, 'Porra, Cláudia! Agora a sorte só volta daqui a seis anos!'),
    ('P14-P02', 'Pacoca', 10.43, 18.72, None, 'Relaxa, Marcão! A camisa tá imunda de novo! Domingo o time ganha! Eu? Eu quero a minha parte do bicho!'),
]
BLEEPS = [('P14-M06', 0.0, 0.70), ('P14-M09', 0.0, 0.30)]   # "Caralho", "Porra": read off the clips' loudness (20 ms frames)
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
