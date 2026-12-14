"""Cut chosen multi-line ElevenLabs takes into one wav per line (mono 44.1 kHz) for Ep. 1 v4.
Segments are [start, end] in seconds of the source take (from ffmpeg silencedetect, -38 dB, 0.35 s),
padded 0.1 s before and 0.15 s after. Writes public/audio/pacoca/<key>.wav (+ same in pacoca_raw)
and the line texts into src/text_pacoca.json."""
import json, subprocess, sys, os
T = '/home/claude/takes4/'
CUTS = [  # key, take, start, end (None = end of file), text
    ('EP1-D01', 'Dirce B', 0.0, 2.42, 'Quem comeu... o meu pudim?'),
    ('EP1-D02', 'Dirce B', 3.87, 7.26, 'Davi, meu amor... você viu o pudim da vovó?'),
    ('EP1-V03', 'Davi B', 0.0, 4.06, 'Que pudim, vó? Aquele com calda? Não vi não.'),
    ('EP1-D04', 'Dirce B', 8.75, 10.92, 'Eu não falei que tinha calda.'),
    ('EP1-V05', 'Davi B', 5.67, None, 'Foi o Paçoca!'),
    ('EP1-D06', 'Dirce B', 12.10, 12.93, 'Paçoca!'),
    ('EP1-P07', 'Pacoca C', 0.0, 5.54, 'Eu sou um cachorro. Eu não abro geladeira. E eu não como de garfo.'),
    ('EP1-P08', 'Pacoca C', 7.61, None, 'Foi o Davi.'),
    ('EP1-D09', 'Dirce B', 14.34, None, 'Ai, meu Paçoquinha... desculpa a vovó. Toma um biscoitinho.'),
    ('EP1-P10', 'Pacoca pudim B', 0.0, None, 'Eu queria era o pudim.'),
]
texts = json.load(open('src/text_pacoca.json'))
for key, take, a, b, text in CUTS:
    src = T + take + '.mp3'
    a = max(0.0, a - 0.1)
    trim = ['-ss', f'{a:.3f}'] + (['-to', f'{b + 0.15:.3f}'] if b else [])
    for d in ('public/audio/pacoca', 'public/audio/pacoca_raw'):
        # areverse/silenceremove twice = strip leading+trailing silence below -45 dB, keep 60 ms
        af = 'silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, *trim, '-af', af, '-ac', '1', '-ar', '44100', f'{d}/{key}.wav'], check=True)
    texts[key] = text
    print(key, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'public/audio/pacoca/{key}.wav'], capture_output=True, text=True).stdout.strip())
json.dump(texts, open('src/text_pacoca.json', 'w'), ensure_ascii=False, indent=1)
