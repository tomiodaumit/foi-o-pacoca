"""Lines are played 6% faster (atempo 1.06, pitch kept) for energy (user 2026-12-14).
Cut chosen multi-line ElevenLabs takes into one wav per line (mono 44.1 kHz) for Ep. 8 O Pix do Davi.
Segments are [start, end] in seconds of the source take (from ffmpeg silencedetect, -38 dB, 0.35 s),
padded 0.1 s before and 0.15 s after. Writes public/audio/pacoca/<key>.wav (+ same in pacoca_raw)
and the line texts into src/text_pacoca.json."""
import json, subprocess, sys, os
T = '/home/claude/takes_ep8/'
CUTS = [  # Ep. 8 "O Pix do Davi" (2026-12-16): one take per character, flow QxVK7acCZI3SwXCBiTYU (560 credits)
    ('EP8-D01', 'Davi', 0.0, 3.89, 'Mãe... faz um Pix rapidinho pra mim? É pro material da faculdade.'),
    ('EP8-C01', 'Claudia', 0.0, 0.78, 'Que material?'),
    ('EP8-D02', 'Davi', 5.20, 5.76, 'Livro.'),
    ('EP8-C02', 'Claudia', 2.55, 3.17, 'Que livro?'),
    ('EP8-D03', 'Davi', 6.81, 7.62, 'De engenharia.'),
    ('EP8-C03', 'Claudia', 4.41, 6.22, 'Você faz educação física, Davi.'),
    ('EP8-D04', 'Davi', 8.65, 12.64, 'Educação física também tem livro, mãe. Livro de... alongamento.'),
    ('EP8-C04', 'Claudia', 7.28, 8.35, 'Quanto é esse livro?'),
    ('EP8-D05', 'Davi', 13.82, 15.28, 'Cento e cinquenta reais.'),
    ('EP8-C05', 'Claudia', 9.25, 12.54, 'Cento e cinquenta?! Esse livro alonga sozinho?'),
    ('EP8-D06', 'Davi', 16.20, 17.21, 'É capa dura, mãe.'),
    ('EP8-C06', 'Claudia', 13.49, 16.37, 'Tá bom. Mandei. Mas eu quero ver esse livro.'),
    ('EP8-C07', 'Claudia', 17.40, 21.69, 'Vasco vence por três a zero?! Davi, que porra é essa?'),
    ('EP8-D07', 'Davi', 18.17, 20.51, 'Não fui eu que apostei! Foi o Paçoca!'),
    ('EP8-P01', 'Pacoca', 0.0, 5.51, 'Eu não tenho Pix! Não tenho CPF. E não sou burro de apostar no Vasco ganhando de três!'),
    ('EP8-D08', 'Davi', 21.44, 24.31, 'Puta merda... era só inverter o placar...'),
    ('EP8-C08', 'Claudia', 22.65, 25.42, 'Tudo bem, filho. Eu também vou fazer um Pix.'),
    ('EP8-D09', 'Davi', 25.35, 25.79, 'Sério?'),
    ('EP8-C09', 'Claudia', 26.17, None, 'Pro seu pai. Com a mensagem: seu filho apostou o livro.'),
    ('EP8-D10', 'Davi', 26.71, None, 'Mãe, não! Caralho!'),
    ('EP8-P02', 'Pacoca', 7.15, None, 'O Marcão vai ficar furioso... ele apostou no Vasco também! Eu? Apostei no Botafogo. Com o Pix do Marcão. Hoje tem picanha!'),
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

# bleeps (amp 0.2): Cláudia "porra" (C07), Davi "merda" (D08), "caralho" (D10); times from ElevenLabs word stamps
# ((t - start) / 1.06); lip sync runs on the raw clips
if __name__ == '__main__':
    import subprocess as _sp
    for k, a, b in [('EP8-C07', 3.22, 3.66), ('EP8-D08', 0.50, 1.22), ('EP8-D10', 1.06, 1.95)]:
        _sp.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)
