"""Lines are played 6% faster (atempo 1.06, pitch kept) for energy (user 2026-12-14).
Cut chosen multi-line ElevenLabs takes into one wav per line (mono 44.1 kHz) for Ep. 2 Não Conta Pra Ninguém.
Segments are [start, end] in seconds of the source take (from ffmpeg silencedetect, -38 dB, 0.35 s),
padded 0.1 s before and 0.15 s after. Writes public/audio/pacoca/<key>.wav (+ same in pacoca_raw)
and the line texts into src/text_pacoca.json."""
import json, subprocess, sys, os
T = '/home/claude/takes_ep2/'
CUTS = [  # Ep. 2 "Não Conta Pra Ninguém" (2026-12-15): one take per character, flow XKNxzDdKVGKLUOS0YxOc
    ('EP2-D01', 'Dirce', 0.0, 4.64, 'Neide... senta aqui. O Jorge arrumou uma namorada.'),
    ('EP2-N01', 'Neide', 0.0, 2.53, 'Mentira! Quem? Da onde?'),
    ('EP2-D02', 'Dirce', 5.58, 8.62, 'Vinte e dois anos. Personal trainer.'),
    ('EP2-N02', 'Neide', 3.72, 7.37, 'Vinte e dois?! O Jorge não sobe nem a escada do prédio!'),
    ('EP2-D03', 'Dirce', 9.55, 11.30, 'Diz que ela tá treinando ele.'),
    ('EP2-N03', 'Neide', 8.48, 10.04, 'Treinando o quê, Dona Dirce?'),
    ('EP2-D04', 'Dirce', 12.20, 17.55, 'Isso eu não perguntei. Mas ele comprou uma calça de academia. Apertada.'),
    ('EP2-N04', 'Neide', 11.09, 13.74, 'Ai, meu Deus. Eu não precisava dessa imagem.'),
    ('EP2-D05', 'Dirce', 18.41, 19.88, 'Não conta pra ninguém, hein.'),
    ('EP2-N05', 'Neide', 14.75, 17.38, 'Eu? Dona Dirce, eu sou um túmulo.'),
    ('EP2-N06', 'Neide', 18.40, 25.77, 'Menina, senta que lá vem. Vinte e dois anos! Personal! O Jorge deve tomar o azulzinho no café da manhã!'),
    ('EP2-N07', 'Neide', 26.78, 29.91, 'Não, não conta pra ninguém, viu? Manda só no grupo da igreja.'),
    ('EP2-P01', 'Pacoca', 0.0, 8.80, 'A Neide é um túmulo, sim. Só que com wi-fi! Ela tem quarenta e sete grupos. Um deles se chama "Vida do Jorge"!'),
    ('EP2-D06', 'Dirce', 20.75, 27.96, 'Neide, sua fofoqueira do caralho! A cidade inteira já sabe! Até o padre me deu os parabéns na missa!'),
    ('EP2-N08', 'Neide', 30.91, 31.83, 'Parabéns por quê?'),
    ('EP2-D07', 'Dirce', 28.84, 30.99, 'Ele achou que a namorada era MINHA!'),
    ('EP2-N09', 'Neide', 32.78, 34.90, 'Eu não falei nada! Foi o Paçoca!'),
    ('EP2-D08', 'Dirce', 31.89, None, 'Tá bom. Mas essa você não conta MESMO. A namorada do Jorge... é ex do Marcão.'),
    ('EP2-N10', 'Neide', 35.78, None, 'Puta que pariu.'),
    ('EP2-P02', 'Pacoca', 10.39, None, 'Agora sim a fofoca ficou boa!'),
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
