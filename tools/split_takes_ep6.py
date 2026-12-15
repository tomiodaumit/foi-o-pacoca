"""Lines are played 6% faster (atempo 1.06, pitch kept) for energy (user 2026-12-14).
Cut chosen multi-line ElevenLabs takes into one wav per line (mono 44.1 kHz) for Ep. 6 O Grupo da Família.
Segments are [start, end] in seconds of the source take (from ffmpeg silencedetect, -38 dB, 0.35 s),
padded 0.1 s before and 0.15 s after. Writes public/audio/pacoca/<key>.wav (+ same in pacoca_raw)
and the line texts into src/text_pacoca.json."""
import json, subprocess, sys, os
T = '/home/claude/takes_ep6/'
CUTS = [  # Ep. 6 "O Grupo da Família" (2026-12-15): one take per character, flow 0K5pEJ68TbEXQGXm734K (654 credits)
    ('EP6-N01', 'Neide', 0.0, 3.74, 'Cláudia... você viu o que tão falando de você no grupo da família?'),
    ('EP6-C01', 'Claudia', 0.0, 3.26, 'De mim?! Eu sou a única santa dessa família.'),
    ('EP6-N02', 'Neide', 4.87, 9.15, 'Escuta: tem uma cunhada que fala que vai pra academia toda terça...'),
    ('EP6-C02', 'Claudia', 5.34, 8.67, 'E vou mesmo. Treino de perna. Pesado.'),
    ('EP6-N03', 'Neide', 10.11, 11.84, '...mas a academia fecha na terça.'),
    ('EP6-C03', 'Claudia', 9.87, 11.10, '...Ah, merda.'),
    ('EP6-N04', 'Neide', 12.86, 16.34, 'E ela volta com cheiro de cerveja e espetinho de coração.'),
    ('EP6-C04', 'Claudia', 12.33, 15.67, 'É o desodorante novo! Linha... masculina.'),
    ('EP6-N05', 'Neide', 17.39, 19.87, 'E o resultado do treino de perna, Cláudia? Cadê?'),
    ('EP6-C05', 'Claudia', 16.71, 19.16, 'Quem foi a filha da puta que mandou isso?!'),
    ('EP6-N06', 'Neide', 20.85, 22.02, 'Foi o Paçoca!'),
    ('EP6-P01', 'Pacoca', 0.0, 8.37, 'Eu nem sei digitar! Mas sei onde ela vai toda terça: boteco do Seu Zé. Cerveja, pagode e karaokê de sofrência!'),
    ('EP6-C06', 'Claudia', 20.23, 25.02, 'Você me deixou... e levou meu Pix!'),
    ('EP6-P02', 'Pacoca', 9.92, 18.37, 'Ela canta mal pra caralho! E sabe quem mandou no grupo? A Neide. Ela tava na mesa do lado. Filmando. Com dois chopes!'),
    ('EP6-C07', 'Claudia', 26.05, 29.19, 'Neide... o que você tava fazendo no boteco numa terça?'),
    ('EP6-N07', 'Neide', 23.00, 23.78, 'Academia.'),
    ('EP6-C08', 'Claudia', 30.19, 31.66, 'Fecha na terça, Neide.'),
    ('EP6-N08', 'Neide', 24.75, 25.58, 'Pra limpeza.'),
    ('EP6-C09', 'Claudia', 32.69, None, 'Terça que vem, a gente vai junto?'),
    ('EP6-N09', 'Neide', 26.60, None, 'Já reservei a mesa.'),
    ('EP6-P03', 'Pacoca', 19.75, None, 'Toda família tem uma fofoqueira. Essa ainda vai junto! E eu vou também... porque o espetinho de coração sempre cai no chão. Terça que vem, me espera!'),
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

# bleeps (amp 0.2): Cláudia "merda" (C03), "puta" (C05), Paçoca "caralho" (P02); times from ElevenLabs word stamps
# ((t - start) / 1.06); lip sync runs on the raw clips
if __name__ == '__main__':
    import subprocess as _sp
    for k, a, b in [('EP6-C03', 0.60, 1.22), ('EP6-C05', 1.08, 1.44), ('EP6-P02', 1.24, 2.06)]:
        _sp.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)
