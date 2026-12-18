"""Posting nº 11 "O Mate da Tia Neide" (old idea Ep. 9): cut the one-take-per-character ElevenLabs takes (flow
edOgQnMy4azPdULfit6k, 597 credits, 2026-12-18) into one wav per line from the word timestamps. Keys P11-* (the
old-numbered EP9-/EP11- keys are taken by postings 9 and 8). Same processing as split_takes_ep10.py.
Voices: Seu Biscoito wkDh3bs87x2JfDbExAwt, Neide z67SZHTKbUky674hbPjW, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep11/<Biscoito|Neide|Pacoca>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep11/'
CUTS = [
    ('P11-B01', 'Biscoito', 0.08, 5.56, 'Olha o mate! Olha o biscoito! Mate gelado: limão, natural, misturado!'),
    ('P11-N01', 'Neide', 0.00, 2.64, 'Moço! Moço do mate! Aqui, ó!'),
    ('P11-B02', 'Biscoito', 6.77, 8.95, 'Pois não, madame. Mate e biscoito?'),
    ('P11-N02', 'Neide', 4.23, 5.12, 'Quanto é o mate?'),
    ('P11-B03', 'Biscoito', 10.24, 11.44, 'Doze, madame.'),
    ('P11-N03', 'Neide', 6.24, 10.08, 'Doze reais? Isso é um puta assalto! Ano passado era oito!'),
    ('P11-B04', 'Biscoito', 12.08, 14.48, 'Ano passado a senhora também tava mais nova.'),
    ('P11-N04', 'Neide', 11.24, 14.24, 'Atrevido. Faz dez e eu te passo meu número.'),
    ('P11-B05', 'Biscoito', 15.60, 18.28, 'Faz doze e eu não conto pro seu marido.'),
    ('P11-N05', 'Neide', 14.80, 17.68, 'Que marido? Eu sou divorciada, meu filho.'),
    ('P11-B06', 'Biscoito', 18.80, 21.72, 'Então quinze. Mulher solteira bebe mais.'),
    ('P11-N06', 'Neide', 18.24, 21.04, 'Tá bom, quinze. E um biscoito de polvilho.'),
    ('P11-N07', 'Neide', 21.72, 24.04, 'Porra, meu biscoito! Quem comeu?!'),
    ('P11-B07', 'Biscoito', 22.24, 25.52, 'Eu é que não fui. Eu vendo, não como.'),
    ('P11-N08', 'Neide', 24.54, 25.96, 'Foi o Paçoca!'),
    ('P11-P01', 'Pacoca', 0.00, 6.80, 'Eu tô enterrado até o pescoço! Quem me enterrou foi ela! Comeu o pacote inteiro e jogou o farelo em mim pra disfarçar!'),
    ('P11-N09', 'Neide', 26.48, 28.96, 'Me vê outro biscoito. E o seu telefone.'),
    ('P11-B08', 'Biscoito', 25.84, 29.15, 'O telefone é do meu filho. Ele gosta de mulher mais experiente.'),
    ('P11-N10', 'Neide', 29.64, 30.92, 'Quantos anos ele tem?'),
    ('P11-B09', 'Biscoito', 29.84, None, 'Vinte e dois.'),
    ('P11-N11', 'Neide', 31.44, None, 'Me vê mais um mate.'),
    ('P11-P02', 'Pacoca', 7.99, None, 'Vinte e dois anos! Eu? Eu só quero que alguém me desenterre antes da maré subir!'),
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
    # bleeps (amp 0.2), windows read off the clips' own loudness (20 ms frames): Neide "puta" (N03), "Porra" (N07)
    for k, a, b in [('P11-N03', 1.66, 1.95), ('P11-N07', 0.0, 0.17)]:
        subprocess.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)
