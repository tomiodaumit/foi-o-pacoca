"""Posting nº 16 "Pote de Sorvete" (01/01, 2026-12-21): cut the one-take-per-character ElevenLabs takes
(flow yvzIuo2HR2tApffauGjN, 566 credits) into one wav per line. Keys PS-*. Each cut ends 0.15 s after its last word,
but never closer than 0.1 s to the next word of the take.
Voices: Cláudia mJ1wJlD04FRhuYGA85ME, Davi x2FgrcF9HBMCnJ36n4G6, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep16/<C|D|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep16/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('PS-C01', 'C', 0.00, 3.28, 3.888, 'DAVI! Cadê o meu sorvete de flocos?!'),
    ('PS-D01', 'D', 0.16, 4.32, 5.04, 'Mãe, é primeiro de janeiro, porra. Fala baixo.'),
    ('PS-C02', 'C', 3.888, 7.68, 8.512, 'Tem FEIJÃO no pote! Eu escondi esse sorvete atrás do frango!'),
    ('PS-D02', 'D', 5.04, 8.88, 9.28, 'Todo pote de sorvete nessa casa tem feijão. É tradição brasileira.'),
    ('PS-C03', 'C', 8.512, 10.80, 11.504, 'Esse não! Esse tinha até etiqueta!'),
    ('PS-D03', 'D', 9.28, 13.52, 13.60, 'Vai ver derreteu e... virou feijão. Calor do Rio, mãe.'),
    ('PS-C04', 'C', 11.504, 13.68, 14.384, 'Sorvete não vira feijão, Davi!'),
    ('PS-D04', 'D', 13.60, 16.333, 16.40, 'Em quarenta graus? Tudo é possível.'),
    ('PS-C05', 'C', 14.384, 17.40, 18.096, 'Davi. Olha pra mim. Quem comeu?'),
    ('PS-D05', 'D', 16.40, 19.84, 20.144, 'Foi o Paçoca! Ele ficou rondando o freezer a noite toda!'),
    ('PS-P01', 'P', 0.00, 11.92, 12.72, 'Eu não alcanço o freezer! Quatro da manhã, voltando do Réveillon, ele comeu o pote inteiro. De colher de pau! Depois lavou, encheu de feijão... e falou: ela nunca vai saber.'),
    ('PS-C06', 'C', 18.096, 20.64, 21.424, 'Você encheu meu pote de sorvete com feijão?!'),
    ('PS-D06', 'D', 20.144, 23.32, 23.60, 'Pra senhora não ficar triste! Feijão também é gelado!'),
    ('PS-C07', 'C', 21.424, 24.48, 25.264, 'Puta merda, Davi. Era o feijão da semana!'),
    ('PS-D07', 'D', 23.60, 27.52, None, 'Relaxa, mãe! Eu compro outro. Vou pedir um Pix pro Tio Jorge.'),
    ('PS-C08', 'C', 25.264, 27.60, None, 'O Tio Jorge tá sem WhatsApp, Davi.'),
    ('PS-P02', 'P', 12.72, 22.64, None, 'Primeiro dia do ano: o Davi já mentiu, a Cláudia já gritou, e o feijão já tá congelado! Eu? Eu sei onde tá o pote de verdade. Atrás da lasanha!'),
]
BLEEPS = [('PS-D01', 2.06, 2.66), ('PS-C07', 0.0, 0.96)]   # "porra", "Puta merda": word timestamps, checked on the clips' loudness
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
