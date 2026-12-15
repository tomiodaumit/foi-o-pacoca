"""Lines are played 6% faster (atempo 1.06, pitch kept) for energy (user 2026-12-14).
Cut chosen multi-line ElevenLabs takes into one wav per line (mono 44.1 kHz) for Ep. 4 Mandei no Grupo Errado.
Segments are [start, end] in seconds of the source take (from ffmpeg silencedetect, -38 dB, 0.35 s),
padded 0.1 s before and 0.15 s after. Writes public/audio/pacoca/<key>.wav (+ same in pacoca_raw)
and the line texts into src/text_pacoca.json."""
import json, subprocess, sys, os
T = '/home/claude/takes_ep4/'
CUTS = [  # Ep. 4 "Mandei no Grupo Errado" (2026-12-15): one take per character, flow Dd195hSs5MUg7krtkt2z
    ('EP4-D01', 'Dirce', 0.0, 6.33, 'Neide, minha filha, você não sabe da última... Senta, que esse áudio é de cinco minutos.'),
    ('EP4-D02', 'Dirce', 7.86, 14.09, 'Primeiro: o pavê da Cláudia. Parece cimento. Quase quebrei a dentadura no Natal.'),
    ('EP4-D03', 'Dirce', 15.38, 21.70, 'Segundo: o Marcão. Aquela barriga... deve tá escondendo o peru de Natal ali dentro.'),
    ('EP4-D04', 'Dirce', 22.74, 28.73, 'E o Jorge com essa namorada? Na idade dele, vai morrer em cima da moça. Pronto, falei.'),
    ('EP4-N01', 'Neide', 0.0, 3.07, 'Dona Dirce... a senhora mandou esse áudio pra onde?'),
    ('EP4-D05', 'Dirce', 29.81, 30.71, 'Pra você, ué.'),
    ('EP4-N02', 'Neide', 5.06, 6.45, 'Mandou no grupo da família.'),
    ('EP4-D06', 'Dirce', 31.79, 33.33, 'Puta que pariu.'),
    ('EP4-N03', 'Neide', 8.06, 11.25, 'Já tem quarenta visualizações. O Marcão tá digitando.'),
    ('EP4-D07', 'Dirce', 34.28, 36.70, 'Apaga! Como é que apaga essa porra?!'),
    ('EP4-N04', 'Neide', 12.78, 15.12, 'Agora não dá mais, Dona Dirce. Já foi.'),
    ('EP4-D08', 'Dirce', 37.69, 40.29, 'Quem mexeu no meu celular? Foi o Paçoca!'),
    ('EP4-P01', 'Pacoca', 0.0, 10.55, 'Ela levou cinco minutos pra gravar. E dois segundos pra destruir a família inteira! Eu tava dormindo... mas ouvi tudo. E concordo com a parte do pavê!'),
    ('EP4-D09', 'Dirce', 41.32, 42.70, 'A Cláudia respondeu...'),
    ('EP4-N05', 'Neide', 16.30, 16.71, 'O quê?'),
    ('EP4-D10', 'Dirce', 43.60, None, 'Um joinha.'),
    ('EP4-N06', 'Neide', 17.90, None, 'Ih... ferrou.'),
    ('EP4-P02', 'Pacoca', 11.24, None, 'Joinha de nora não é joinha. É declaração de guerra! Esse ano o Natal vai ser em duas casas... e eu vou nas duas. Pela comida!'),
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

# bleeps (amp 0.2): Dirce "pariu" (D06) and "porra" (D07); lip sync runs on the raw clips (bleeps break alignment)
if __name__ == '__main__':
    import subprocess as _sp
    for k, a, b in [('EP4-D06', 0.66, 1.42), ('EP4-D07', 1.90, 2.30)]:
        _sp.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)
