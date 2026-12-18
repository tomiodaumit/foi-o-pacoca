"""Posting nº 10 "O Celular do Davi": cut the one-take-per-character ElevenLabs takes (flow ENLWgEnUZYRYhxGicBGz,
606 credits, 2026-12-17) into one wav per line from the word timestamps. Same processing as split_takes_ep3.py:
atempo 1.06, leading/trailing silence stripped, mono 44.1 kHz, into public/audio/pacoca(_raw) + src/text_pacoca.json.
Voices: Nonato 2n6rnkiE5rqcZVQJjN6G, Davi x2FgrcF9HBMCnJ36n4G6, Paçoca rNNT4bjZrU5AEFnkWCUO (stability 0.4, similarity 0.75).
Takes in /home/claude/takes_ep10/<Davi|Nonato|Pacoca>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep10/'
CUTS = [
    ('EP10-D01', 'Davi', 0.00, 3.20, 'Cadê meu celular? Cadê a porra do meu celular?'),
    ('EP10-D02', 'Davi', 5.04, 12.11, 'Bolso, bolso, bolso... Carteira tá aqui. Chave tá aqui. Dignidade, não sei.'),
    ('EP10-D03', 'Davi', 13.48, 15.52, 'Ô, tio... esse celular aí é seu?'),
    ('EP10-N01', 'Nonato', 0.00, 1.44, 'Não. É seu.'),
    ('EP10-D04', 'Davi', 16.48, 18.44, 'Ah, então o senhor pegou!'),
    ('EP10-N02', 'Nonato', 2.87, 8.16, 'Peguei. Do chão. Às quatro da manhã. Você tava deitado no meu papelão.'),
    ('EP10-D05', 'Davi', 18.96, 19.72, 'Eu?'),
    ('EP10-N03', 'Nonato', 9.19, 11.31, 'Cantando Zeca Pagodinho pro poste.'),
    ('EP10-D06', 'Davi', 20.24, 21.28, 'Mentira.'),
    ('EP10-N04', 'Nonato', 12.28, 16.08, 'Tá filmado. No seu celular. Filmei pra você acreditar.'),
    ('EP10-D07', 'Davi', 21.83, 23.36, 'Quem me deixou beber daquele jeito?'),
    ('EP10-D08', 'Davi', 24.24, 25.68, 'Foi o Paçoca!'),
    ('EP10-P01', 'Pacoca', 0.00, 9.47, 'Eu durmo do lado do Seu Nonato. Ele me dá metade do pão todo dia. O Davi deve dinheiro pra metade da rua. O Seu Nonato é o único que nunca pediu nada!'),
    ('EP10-D09', 'Davi', 26.23, 31.76, 'Catorze ligações da minha mãe... e um Pix de cinquenta reais. Pro senhor?'),
    ('EP10-N05', 'Nonato', 17.02, 20.16, 'Às quatro e dez. Disse que eu era seu melhor amigo.'),
    ('EP10-D10', 'Davi', 31.84, 33.20, 'Eu tava muito bêbado.'),
    ('EP10-N06', 'Nonato', 21.03, 22.72, 'Também me chamou pro seu casamento.'),
    ('EP10-D11', 'Davi', 34.29, 36.80, 'Então... me devolve os cinquenta?'),
    ('EP10-N07', 'Nonato', 23.59, None, 'Já comprei pão. Metade é do Paçoca.'),
    ('EP10-D12', 'Davi', 36.88, None, 'Ah, qual é, caralho...'),
    ('EP10-P02', 'Pacoca', 11.32, None, 'O Davi gastou duzentos no bar e cinquenta no único amigo de verdade. Melhor investimento que ele já fez! Eu? Fico com a metade do pão!'),
]
if __name__ == '__main__':
    texts = json.load(open('src/text_pacoca.json'))
    for key, take, a, b, text in CUTS:
        src = T + take + '.mp3'; a = max(0.0, a - 0.1)
        trim = ['-ss', f'{a:.3f}'] + (['-to', f'{b + 0.15:.3f}'] if b else [])
        for d in ('public/audio/pacoca', 'public/audio/pacoca_raw'):
            af = 'atempo=1.06,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', *trim, '-i', src, '-af', af, '-ac', '1', '-ar', '44100', f'{d}/{key}.wav'], check=True)
        texts[key] = text
        print(key, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'public/audio/pacoca/{key}.wav'], capture_output=True, text=True).stdout.strip())
    json.dump(texts, open('src/text_pacoca.json', 'w'), ensure_ascii=False, indent=1)
    # bleeps (amp 0.2), windows read off the clips' own loudness (20 ms frames): Davi "porra" (D01), "caralho" (D12)
    for k, a, b in [('EP10-D01', 1.96, 2.31), ('EP10-D12', 0.83, 1.42)]:
        subprocess.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)
