"""Posting nº 9 "O Uber Cancelou": cut the one-take-per-character ElevenLabs takes (flow EuAAj01oo9oUZY6jbIHq,
643 credits, 2026-12-17) into one wav per line from the word timestamps. Same processing as split_takes_ep3.py:
atempo 1.06, leading/trailing silence stripped, mono 44.1 kHz, into public/audio/pacoca(_raw) + src/text_pacoca.json.
Voices: Bia S3QfEthxt8rXchPWLdcC, Davi x2FgrcF9HBMCnJ36n4G6, Paçoca rNNT4bjZrU5AEFnkWCUO (stability 0.4, similarity 0.75).
Takes in /home/claude/takes_ep9/<Bia|Davi|Pacoca>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep9/'
CUTS = [
    ('EP9-B01', 'Bia', 0.00, 3.15, 'Cancelou. De novo. É o quinto!'),
    ('EP9-D01', 'Davi', 0.00, 2.76, 'Vai aonde toda arrumada desse jeito?'),
    ('EP9-B02', 'Bia', 4.92, 7.92, 'Encontro. Era pra eu ter chegado faz meia hora.'),
    ('EP9-D02', 'Davi', 3.74, 6.51, 'Com quem? O do Tinder ou o da academia?'),
    ('EP9-B03', 'Bia', 9.04, 10.29, 'Não é da tua conta.'),
    ('EP9-D03', 'Davi', 7.72, 10.40, 'Eles cancelam por causa do cachorro, Bia.'),
    ('EP9-B04', 'Bia', 11.20, 13.36, 'Eu não tô levando o cachorro!'),
    ('EP9-D04', 'Davi', 10.96, 14.08, 'Mas ele tá do teu lado. O motorista vê no mapa.'),
    ('EP9-B05', 'Bia', 13.92, 17.16, 'Motorista não vê cachorro no mapa, seu merda!'),
    ('EP9-B06', 'Bia', 17.76, 21.20, 'Sexto. "Passageira com avaliação baixa."'),
    ('EP9-D05', 'Davi', 14.64, 18.68, 'Quatro vírgula dois, Bia? Isso é nota de quem vomita no carro.'),
    ('EP9-B07', 'Bia', 21.75, 23.60, 'Quem me deu nota baixa?!'),
    ('EP9-D06', 'Davi', 19.20, 20.60, 'Foi o Paçoca!'),
    ('EP9-P01', 'Pacoca', 0.00, 10.16, 'Eu não dou nota. Eu nem tenho celular! Quem deu foi o motorista do Carnaval. Ela vomitou no banco de trás depois do bloco. O cara achou purpurina no ar-condicionado até março!'),
    ('EP9-B08', 'Bia', 24.16, 28.56, 'Aceitou! Rodrigo, carro prata... Rodrigo?!'),
    ('EP9-D07', 'Davi', 21.18, 24.08, 'Teu ex? Aquele que sumiu com o teu carregador?'),
    ('EP9-B09', 'Bia', 29.12, 31.60, 'Ele virou motorista de aplicativo?'),
    ('EP9-D08', 'Davi', 24.77, None, 'Virou motorista do teu encontro.'),
    ('EP9-B10', 'Bia', 32.16, 35.56, 'Quer saber? Eu vou. Mas no banco de trás.'),
    ('EP9-B11', 'Bia', 36.21, None, 'Tarifa dinâmica?! Aquele filho da puta!'),
    ('EP9-P02', 'Pacoca', 11.68, None, 'Nota quatro vírgula dois, e o único que aceitou foi o ex. O aplicativo sabe das coisas! Eu? Dou cinco estrelas pro Rodrigo. Ele sempre me trazia petisco!'),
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
    # bleeps (amp 0.2), windows read off the clips' own loudness (20 ms frames): Bia "merda" (B05), "puta" (B11)
    for k, a, b in [('EP9-B05', 1.98, 2.62), ('EP9-B11', 2.66, 3.18)]:
        subprocess.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)
