"""Posting nº 23 "IPTU Chegou" (08/01, 2026-12-24): cut the one-take-per-character ElevenLabs takes
(flow 2t8mdXG6WckF3yb08nsH, 536 credits) into one wav per line. Keys IP-*. Each cut ends 0.15 s after its last word,
but never closer than 0.1 s to the next word of the take. After cutting, check every clip ends quiet.
Voices: Marcão arl1SFcQOI9Y2XIT6S8i, Cláudia mJ1wJlD04FRhuYGA85ME, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep23/<M|C|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep23/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('IP-M01', 'M', 0.00, 3.68, 4.512, 'Cláudia! Economizei mil e oitocentos reais no IPTU!'),
    ('IP-C01', 'C', 0.00, 1.20, 2.272, 'Como assim, Marcão?'),
    ('IP-M02', 'M', 4.512, 9.12, 9.488, 'Desconto de noventa por cento, pagando hoje no Pix! Veio no WhatsApp da prefeitura.'),
    ('IP-C02', 'C', 2.272, 3.84, 4.72, 'Prefeitura tem WhatsApp?'),
    ('IP-M03', 'M', 9.488, 11.76, 12.28, 'Tem até foto de perfil. O brasão!'),
    ('IP-C03', 'C', 4.72, 6.96, 7.744, 'Rio de Janero, Marcão. Sem o I.'),
    ('IP-M04', 'M', 12.28, 15.48, 15.74, 'Economia de tinta. A prefeitura tá cortando gastos.'),
    ('IP-C04', 'C', 7.744, 9.24, 9.68, 'E pra quem foi o Pix?'),
    ('IP-C05', 'C', 9.68, 12.96, 13.58, 'Wellington?! É o mesmo que clonou o WhatsApp do Jorge!'),
    ('IP-M05', 'M', 15.74, 17.36, 17.58, 'Vai ver ele passou no concurso.'),
    ('IP-C06', 'C', 13.58, 15.84, 16.56, 'E o carnê de verdade, que chegou ontem? Cadê?'),
    ('IP-M06', 'M', 17.58, 19.76, 20.22, 'Foi o Paçoca! Ele comeu o carnê!'),
    ('IP-P01', 'P', 0.00, 11.76, 12.48, 'Eu não comi carnê nenhum! Ele dobrou o carnê e enfiou debaixo do pé da mesa. A mesa balança desde dois mil e dezenove! O aviso tava escrito em negrito. Bem embaixo do pé da mesa!'),
    ('IP-C07', 'C', 16.56, 19.92, 20.40, 'Dois mil e cem reais, Marcão. Mais multa.'),
    ('IP-M07', 'M', 20.22, 21.92, 21.98, 'Puta que pariu...'),
    ('IP-C08', 'C', 20.40, 22.16, 22.56, 'Pelo menos a mesa não balança.'),
    ('IP-M08', 'M', 21.98, 24.24, 24.69, 'Vou mandar mensagem pro Wellington. Vai que ele devolve.'),
    ('IP-M09', 'M', 24.69, 25.36, None, 'Quanto?'),
    ('IP-C09', 'C', 22.56, 23.84, None, 'Porra, Marcão!'),
    ('IP-P02', 'P', 12.48, 18.32, None, 'Eu? Eu também mandei um Pix pro Wellington! Ele prometeu ração com noventa por cento de desconto!'),
]
BLEEPS = [('IP-M07', 0.04, 1.36), ('IP-C09', 0.02, 0.37)]   # "Puta que pariu"; "Porra" (read off the clips' loudness)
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
