"""Lines are played 6% faster (atempo 1.06, pitch kept) for energy (user 2026-12-14).
Cut chosen multi-line ElevenLabs takes into one wav per line (mono 44.1 kHz) for Ep. 5 Caiu a Luz no Fla-Flu.
Segments are [start, end] in seconds of the source take (from ffmpeg silencedetect, -38 dB, 0.35 s),
padded 0.1 s before and 0.15 s after. Writes public/audio/pacoca/<key>.wav (+ same in pacoca_raw)
and the line texts into src/text_pacoca.json."""
import json, subprocess, sys, os
T = '/home/claude/takes_ep5/'
CUTS = [  # Ep. 5 "Caiu a Luz no Fla-Flu" (2026-12-16): one take per character, flow 5zqdjVp0RBeEjSVZfayz (598 credits)
    ('EP5-D01', 'Davi', 0.0, 2.62, 'Pênalti! Pênalti pro Flamengo no último min'),
    ('EP5-D02', 'Davi', 3.90, 5.56, 'Não, não, não, caralho!'),
    ('EP5-B01', 'Bia', 0.0, 2.33, 'Meu celular tá com três por cento.'),
    ('EP5-D03', 'Davi', 6.39, 8.43, 'Eu tenho cinquenta reais nesse pênalti!'),
    ('EP5-B02', 'Bia', 3.72, 4.75, 'Apostou de novo?'),
    ('EP5-D04', 'Davi', 9.30, 9.92, 'Investi.'),
    ('EP5-B03', 'Bia', 6.28, 12.16, 'Na bet, Davi. Igual o meu salário de estágio que você investiu mês passado.'),
    ('EP5-D05', 'Davi', 10.52, 11.39, 'Liga pra Light!'),
    ('EP5-B04', 'Bia', 13.13, 17.55, 'Com três por cento? Tô usando a lanterna pra não morrer de calor.'),
    ('EP5-D06', 'Davi', 12.09, 13.60, 'Lanterna não esfria nada.'),
    ('EP5-B05', 'Bia', 18.51, 20.13, 'Psicologicamente esfria.'),
    ('EP5-D07', 'Davi', 14.16, 15.47, 'Quem derrubou o disjuntor?!'),
    ('EP5-B06', 'Bia', 21.12, 26.30, 'Você ligou dois ventiladores, o ar no dezesseis e a air fryer ao mesmo tempo.'),
    ('EP5-D08', 'Davi', 16.22, 17.20, 'Foi o Paçoca!'),
    ('EP5-P01', 'Pacoca', 0.0, 7.47, 'Eu não sei o que é disjuntor! Mas sei que o Davi tava fritando pastel às dez da noite, de cueca, com o ar no dezesseis!'),
    ('EP5-J01', 'Jorge', 0.0, None, 'Defendeu! Chupa, Flamengo!'),
    ('EP5-D09', 'Davi', 18.06, 22.92, 'Perdi o pênalti e os cinquenta conto. No escuro. Puta que pariu.'),
    ('EP5-B07', 'Bia', 27.26, 27.77, 'Morreu.'),
    ('EP5-D10', 'Davi', 23.83, None, 'E o meu?'),
    ('EP5-B08', 'Bia', 28.86, None, 'O seu tá carregando desde as oito. Na tomada da air fryer.'),
    ('EP5-P02', 'Pacoca', 8.51, None, 'Quarenta graus, sem luz e sem dinheiro. Bem-vindo ao verão carioca! Eu? Fiquei com o pastel.'),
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

# bleeps (amp 0.2): Davi "caralho" (D02), "puta que pariu" (D09); times from ElevenLabs word stamps ((t - start) / 1.06)
if __name__ == '__main__':
    import subprocess as _sp
    for k, a, b in [('EP5-D02', 0.90, 1.56), ('EP5-D09', 3.44, 4.55)]:
        _sp.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)
