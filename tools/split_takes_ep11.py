"""Lines are played 6% faster (atempo 1.06, pitch kept) for energy (user 2026-12-14).
Cut chosen multi-line ElevenLabs takes into one wav per line (mono 44.1 kHz) for Ep. 11 Só Descansando os Olhos.
Segments are [start, end] in seconds of the source take (from ffmpeg silencedetect, -38 dB, 0.35 s),
padded 0.1 s before and 0.15 s after. Writes public/audio/pacoca/<key>.wav (+ same in pacoca_raw)
and the line texts into src/text_pacoca.json."""
import json, subprocess, sys, os
T = '/home/claude/takes_ep11/'
CUTS = [  # Ep. 11 "Só Descansando os Olhos" (2026-12-16): one take per character, flow bswOHO27qgYfaIvXfNPq (563 credits);
          # segments from the ElevenLabs word timestamps
    ('EP11-C01', 'Claudia', 0.0, 2.24, 'Marcão, você sabe que dia é hoje?'),
    ('EP11-M01', 'Marcao', 0.0, 1.60, 'Final do campeonato, amor.'),
    ('EP11-C02', 'Claudia', 4.32, 7.80, 'Vinte anos de casados. Hoje!'),
    ('EP11-M02', 'Marcao', 3.04, 6.64, 'Caramba... vinte anos e você continua uma gata.'),
    ('EP11-C03', 'Claudia', 8.96, 11.20, 'Eu reservei aquele restaurante de frutos do mar.'),
    ('EP11-M03', 'Marcao', 7.68, 12.48, 'Amor, é a final! Depois do jogo a gente comemora... do jeito que você gosta.'),
    ('EP11-C04', 'Claudia', 12.40, 13.52, 'Promete?'),
    ('EP11-M04', 'Marcao', 13.49, 15.28, 'Prometo. Hoje tem prorrogação.'),
    ('EP11-C05', 'Claudia', 14.23, 15.20, 'Vou cobrar, hein.'),
    ('EP11-SNORE', 'Marcao', 16.10, 17.75, '(ronco)'),
    ('EP11-C06', 'Claudia', 16.60, 18.72, 'Marcão. MARCÃO!'),
    ('EP11-M05', 'Marcao', 18.48, 22.40, 'Caralho! Tô vendo, tô vendo! Zero a zero, jogo truncado.'),
    ('EP11-C07', 'Claudia', 20.37, 25.44, 'Acabou faz uma hora, seu merda. Foi três a dois. Com pênalti.'),
    ('EP11-M06', 'Marcao', 23.43, 24.64, 'Quem desligou o despertador?'),
    ('EP11-C08', 'Claudia', 26.30, 28.40, 'Que despertador, Marcão?'),
    ('EP11-M07', 'Marcao', 25.43, 26.40, 'Foi o Paçoca!'),
    ('EP11-P01', 'Pacoca', 0.0, 9.12, 'Ele dormiu no hino! Roncou nos cinco gols! Acordou só pra culpar o cachorro. E, segundo a Cláudia, dormiu na lua de mel também!'),
    ('EP11-C09', 'Claudia', 29.18, 32.68, 'Boa noite, Marcão. Vou dormir. Sozinha.'),
    ('EP11-M08', 'Marcao', 27.34, None, 'Amor... e a prorrogação?'),
    ('EP11-C10', 'Claudia', 33.44, None, 'Vai pros pênaltis com o Paçoca.'),
    ('EP11-P02b', 'Pacoca_P02b', 0.0, None, 'Quem desligou o despertador? Fui eu. Hoje a cama é minha!'),  # v2 ending (user pick, 36 credits)
    ('EP11-P02', 'Pacoca', 10.56, None, 'Vinte anos sem prorrogação nessa casa! Mas hoje a Cláudia deixou eu dormir na cama. Do lado dela! Eu? Eu fico acordadinho.'),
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

# bleeps (amp 0.2): Marcão "caralho" (M05, word 18.48-19.24), Cláudia "merda" (C07, word 21.84-22.28);
# window = (word - cut start + 0.1 pad - leading trim) / 1.06, checked against the clip's own audio
if __name__ == '__main__':
    import subprocess as _sp
    for k, a, b in [('EP11-M05', 0.02, 0.78), ('EP11-C07', 1.38, 1.82)]:
        _sp.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)
