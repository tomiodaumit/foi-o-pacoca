"""Posting nº 24 "Volta ao Trabalho" (09/01, 2026-12-26): cut the one-take-per-character ElevenLabs takes
(flow dWKUuSBpjARNFWwpNU9j, 495 credits) into one wav per line. Keys VT-*. Each cut ends 0.15 s after its last word,
but never closer than 0.1 s to the next word of the take. After cutting, check every clip ends quiet.
Voices: Bia S3QfEthxt8rXchPWLdcC (B01/B02 with [sick, weak voice] + [coughs] tags), Davi x2FgrcF9HBMCnJ36n4G6,
Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75). Takes in /home/claude/takes_ep24/<B|D|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep24/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('VT-B01', 'B', 0.00, 8.12, 8.704, 'Bom dia, chefe... hoje não vou conseguir. Tô de cama. Quarenta de febre...'),
    ('VT-D01', 'D', 0.00, 2.16, 2.832, 'Quarenta graus é aqui na laje.'),
    ('VT-B02', 'B', 8.704, 13.10, 13.84, 'Fica quieto, Davi! A câmera tá desligada, eles só ouvem a voz.'),
    ('VT-B03', 'B', 13.84, 19.16, 19.72, 'Acho que é virose... o médico mandou repouso absoluto.'),
    ('VT-D02', 'D', 2.832, 4.16, 4.704, 'Repouso com caipirinha?'),
    ('VT-B04', 'B', 19.72, 22.92, 23.42, 'Caipirinha é vitamina C, Davi. Tem limão.'),
    ('VT-B05', 'B', 23.42, 26.28, 26.78, 'Piscina?... Por que ele falou piscina?'),
    ('VT-D03', 'D', 4.704, 6.667, 7.60, 'Bia... a câmera tá ligada.'),
    ('VT-B06', 'B', 26.78, 28.96, 29.90, 'Puta que pariu! Desde quando?!'),
    ('VT-D04', 'D', 7.60, 9.12, 9.52, 'Desde o bom dia, chefe.'),
    ('VT-B07', 'B', 29.90, 33.48, 33.90, 'Foi o Paçoca! Ele pisou no celular e ligou a câmera!'),
    ('VT-P01', 'P', 0.00, 8.347, 9.32, 'Eu nem encostei nesse celular! A câmera tava ligada desde as nove. A firma inteira viu ela passar protetor no Davi. Duas vezes!'),
    ('VT-B08', 'B', 33.90, 34.96, 36.01, 'E agora, Davi?'),
    ('VT-D05', 'D', 9.52, 10.96, 11.36, 'Fala que é fundo virtual.'),
    ('VT-B09', 'B', 36.01, 38.24, 38.81, 'Chefe... é um fundo virtual!'),
    ('VT-D06', 'D', 11.36, 13.60, None, 'Oi, chefe dela! Feliz ano novo!'),
    ('VT-B10', 'B', 38.81, 39.76, None, 'Porra, Davi!'),
    ('VT-P02', 'P', 9.32, 16.40, None, 'Eu? Eu tenho o melhor emprego dessa casa! Trabalho deitado, ganho em ração... e ninguém liga a minha câmera!'),
]
BLEEPS = [('VT-B06', 0.04, 1.08), ('VT-B10', 0.0, 0.27)]   # "Puta que pariu"; "Porra" (read off the clips' loudness)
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
