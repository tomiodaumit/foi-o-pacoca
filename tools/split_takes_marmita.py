"""Lines are played 6% faster (atempo 1.06, pitch kept) for energy (user 2026-12-14).
Cut chosen multi-line ElevenLabs takes into one wav per line (mono 44.1 kHz) for Ep. 1 A Marmita da Bia.
Segments are [start, end] in seconds of the source take (from ffmpeg silencedetect, -38 dB, 0.35 s),
padded 0.1 s before and 0.15 s after. Writes public/audio/pacoca/<key>.wav (+ same in pacoca_raw)
and the line texts into src/text_pacoca.json."""
import json, subprocess, sys, os
T = '/home/claude/takes_ep1m/'
CUTS = [  # Ep. 1 "A Marmita da Bia" (test run, 2026-12-14): one take per character, flow 5UgDtdB85qYxM73uMAqX
    # user 2026-12-15: no swear in Bia's opening line -> re-recorded alone (BiaB01, 29 credits); no bleep on B01 any more
    ('EP1M-B01', 'BiaB01', 0.0, None, 'Quem comeu o meu strogonoff? Tava escrito "Bia. Não mexe"!'),
    ('EP1M-V01', 'Davi', 0.0, 0.94, 'Que strogonoff?'),
    ('EP1M-B02', 'Bia', 6.44, 10.69, 'O da marmita. Com meu nome. Em caneta permanente.'),
    ('EP1M-V02', 'Davi', 2.82, 5.77, 'Ah, aquele. Tava com uma cara estranha.'),
    ('EP1M-B03', 'Bia', 11.96, 12.95, 'Estranha como?'),
    ('EP1M-V03', 'Davi', 7.50, 9.89, 'Estranha de... vencido.'),
    ('EP1M-B04', 'Bia', 14.27, 15.57, 'Eu fiz ontem, Davi.'),
    ('EP1M-V04', 'Davi', 11.56, 12.90, 'Então foi o Paçoca!'),
    ('EP1M-B05', 'Bia', 17.10, 22.40, 'O Paçoca abriu a geladeira, esquentou no micro-ondas por dois minutos e lavou o pote?'),
    ('EP1M-V05', 'Davi', 14.51, 15.95, 'Ele é muito inteligente.'),
    ('EP1M-B06', 'Bia', 23.58, 25.18, 'E deixou o garfo na pia?'),
    ('EP1M-V06', 'Davi', 17.46, 18.44, 'Ele tá aprendendo.'),
    # Paçoca re-recorded with more energy (user 2026-12-14: "sarcástico mas com um pouco mais energia"): stability 0.4, take E1, 203 Hz
    ('EP1M-P01', 'PacocaE1', 0.0, 9.19, 'Eu não sei abrir geladeira! Mas às três da manhã entrou uma moça aqui com o salto na mão... e o Davi falou: "Tá com fome, gata? Eu cozinho!"'),
    ('EP1M-B07', 'Bia', 26.39, 34.13, 'Achei. Story da Larissa, três e meia da manhã: "o boy cozinhou pra mim". Foto do MEU strogonoff.'),
    ('EP1M-V07', 'Davi', 19.94, 21.17, 'Como você sabe que é o seu?'),
    ('EP1M-B08', 'Bia', 35.49, 38.51, 'Tá aparecendo o pote, Davi. Tá escrito Bia.'),
    ('EP1M-B09', 'Bia', 39.75, 40.87, 'Vou responder o story.'),
    ('EP1M-V08', 'Davi', 22.66, None, 'Bia, não, caralho!'),
    ('EP1M-B10', 'Bia', 42.13, None, 'Que bom que gostou. Da próxima vez ele te leva pra jantar com o dinheiro dele.'),
    ('EP1M-P02', 'PacocaE1', 10.17, None, 'O Davi não cozinha! Só esquenta o que é dos outros. Igualzinho os namoros dele!'),
]
texts = json.load(open('src/text_pacoca.json'))
for key, take, a, b, text in CUTS:
    src = T + take + '.mp3'
    a = max(0.0, a - 0.1)
    trim = ['-ss', f'{a:.3f}'] + (['-to', f'{b + 0.15:.3f}'] if b else [])
    for d in ('public/audio/pacoca', 'public/audio/pacoca_raw'):
        # areverse/silenceremove twice = strip leading+trailing silence below -45 dB, keep 60 ms
        af = 'atempo=1.06,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *trim, '-i', src, '-af', af, '-ac', '1', '-ar', '44100', f'{d}/{key}.wav'], check=True)
    texts[key] = text
    print(key, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'public/audio/pacoca/{key}.wav'], capture_output=True, text=True).stdout.strip())
json.dump(texts, open('src/text_pacoca.json', 'w'), ensure_ascii=False, indent=1)
