"""nº 25 "O Novo Namorado da Neide" (10/01, 2026-12-28): cut the one-take-per-character ElevenLabs takes
(flow U619qdLRsAs0qAKrlAoE, 617 credits) into one wav per line. Keys NN-*. Starts/ends from the take's word timings.
Voices: Neide z67SZHTKbUky674hbPjW, Cláudia mJ1wJlD04FRhuYGA85ME, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep25/<N|C|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep25/'
# key, take, cut start, cut end (both in the take; placed inside the silence between lines), text
CUTS = [
    ('NN-N01', 'N', 0.000, 4.860, 'Cláudia, eu tô apaixonada. O Valdir é perfeito!'),
    ('NN-C01', 'C', 0.000, 3.060, 'O do aplicativo? Que você conheceu semana passada?'),
    ('NN-N02', 'N', 4.880, 8.600, 'Empresário! Trabalha com importação. Tem até um Corolla.'),
    ('NN-C02', 'C', 3.460, 4.640, 'Corolla de quem?'),
    ('NN-N03', 'N', 8.760, 11.620, 'Do primo. Mas ele dirige como se fosse dele!'),
    ('NN-C03', 'C', 5.160, 7.640, 'E cadê o colar de ouro da sua mãe, Neide?'),
    ('NN-N04', 'N', 11.800, 15.360, 'Meu colar! Tava aqui ontem... quando o Valdir me abraçou!'),
    ('NN-C04', 'C', 8.100, 10.140, 'Ele te abraçou e o colar sumiu?'),
    ('NN-N05', 'N', 15.380, 18.540, 'Não, não... Foi o Paçoca! Ele comeu meu colar!'),
    ('NN-P01', 'P', 0.000, 9.240, 'Eu não comi colar nenhum. O Valdir abraçou a Neide e o colar escorregou direto pro bolso dele. Junto com o controle da TV, duas colheres e a picanha do congelador.'),
    ('NN-C05', 'C', 10.500, 12.140, 'A picanha também?!'),
    ('NN-N06', 'N', 18.700, 21.400, 'Ele disse que era pra mãe dele, que tá doente...'),
    ('NN-C06', 'C', 12.660, 15.800, '...Neide. Cadê a minha aliança?'),
    ('NN-N07', 'N', 21.500, 24.100, 'Ai, coitado... ele tá preso!'),
    ('NN-C07', 'C', 16.180, 18.380, 'Porra, Neide! Ele é golpista!'),
    ('NN-N08', 'N', 24.320, 26.720, '...Mas ele beija tão bem.'),
    ('NN-C08', 'C', 18.680, 20.320, 'Puta que pariu.'),
    ('NN-P02', 'P', 9.380, 14.080, 'Eu? Eu fiquei com o sapato dele. Ele saiu tão rápido que foi embora descalço!'),
]
BLEEPS = [('NN-C07', 0.03, 0.45), ('NN-C08', 0.03, 1.28)]   # "Porra"; "Puta que pariu" (read off the clips' loudness)
if __name__ == '__main__':
    texts = json.load(open('src/text_pacoca.json'))
    for key, take, a, end, text in CUTS:
        src = T + take + '.mp3'
        for d in ('public/audio/pacoca', 'public/audio/pacoca_raw'):
            af = 'atempo=1.06,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,afade=t=in:d=0.12,areverse'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{end:.3f}', '-i', src, '-af', af, '-ac', '1', '-ar', '44100', f'{d}/{key}.wav'], check=True)
        texts[key] = text
        print(key, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'public/audio/pacoca/{key}.wav'], capture_output=True, text=True).stdout.strip())
    json.dump(texts, open('src/text_pacoca.json', 'w'), ensure_ascii=False, indent=1)
    for k, a, b in [x for x in BLEEPS if x[2] > 0]:
        subprocess.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)
