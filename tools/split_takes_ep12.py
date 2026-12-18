"""Posting nº 12 "Gatonet": cut the one-take-per-character ElevenLabs takes (flow cHIgIcSYsdWRpYtPPbWh, 538 credits,
2026-12-18) into one wav per line. Keys P12-*. Each cut ends 0.15 s after its last word, but never closer than 0.1 s
to the next word of the take (nº 11's B08 caught the start of the next line).
Voices: Tio Jorge 9fx5ISJzAHjYq5OapCRc, Marcão arl1SFcQOI9Y2XIT6S8i, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep12/<Jorge|Marcao|Pacoca>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep12/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('P12-J01', 'Jorge', 0.00, 6.56, 7.92, 'Marcão, olha o que eu trouxe: a caixinha mágica! Todos os canais, trinta reais por mês.'),
    ('P12-M01', 'Marcao', 0.00, 2.72, 4.32, 'Todos? Até o pay-per-view do Brasileirão?'),
    ('P12-J02', 'Jorge', 7.92, 14.96, 16.42, 'Brasileirão, Champions, filme que nem estreou no cinema... e uns canais que é melhor a Cláudia não ver.'),
    ('P12-M02', 'Marcao', 4.32, 6.72, 8.08, 'Isso é gatonet, Jorge. É crime.'),
    ('P12-J03', 'Jorge', 16.42, 20.24, 20.80, 'Crime é pagar duzentos e cinquenta reais pra ver o Flamengo perder.'),
    ('P12-M03', 'Marcao', 8.08, 9.12, 10.08, 'Liga essa porra.'),
    ('P12-M04', 'Marcao', 10.08, 12.88, 13.60, 'Não, não, não! Travou! Travou no pênalti!'),
    ('P12-J04', 'Jorge', 20.80, 25.24, 25.84, 'Calma! Tira da tomada e liga de novo. Sempre funciona.'),
    ('P12-M05', 'Marcao', 13.60, 15.60, 16.37, 'Caralho, Jorge, o jogo é ao vivo!'),
    ('P12-J05', 'Jorge', 25.84, 29.52, None, 'Ih... derrubaram o servidor. Vou ali comprar pão.'),
    ('P12-M06', 'Marcao', 16.37, 20.32, 20.70, 'Trinta reais por mês, Jorge! Eu paguei o ano inteiro adiantado!'),
    ('P12-M07', 'Marcao', 20.70, 22.24, 22.64, 'Quem foi que denunciou a gente?'),
    ('P12-M08', 'Marcao', 22.64, 23.92, 24.30, 'Foi o Paçoca!'),
    ('P12-P01', 'Pacoca', 0.00, 6.96, 8.069, 'Eu não denunciei ninguém! Quem ligou pra polícia foi a Cláudia! Ela achou os canais que o Tio Jorge falou que era melhor ela não ver!'),
    ('P12-M09', 'Marcao', 24.30, 26.08, None, 'A Cláudia viu os canais?!'),
    ('P12-P02', 'Pacoca', 8.069, 15.28, None, 'Viu! E agora ela assinou o streaming com o seu cartão! Eu? Eu fico com o canal de desenho!'),
]
BLEEPS = [('P12-M03', 0.58, 1.02), ('P12-M05', 0.03, 0.62)]   # read off the clips' loudness (20 ms frames): "porra", "Caralho"
if __name__ == '__main__':
    texts = json.load(open('src/text_pacoca.json'))
    for key, take, a, b, nxt, text in CUTS:
        src = T + take + '.mp3'; a = max(0.0, a - 0.1)
        end = b + 0.15 if nxt is None else min(b + 0.15, nxt - 0.1)
        for d in ('public/audio/pacoca', 'public/audio/pacoca_raw'):
            af = 'atempo=1.06,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{end:.3f}', '-i', src, '-af', af, '-ac', '1', '-ar', '44100', f'{d}/{key}.wav'], check=True)
        texts[key] = text
        print(key, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'public/audio/pacoca/{key}.wav'], capture_output=True, text=True).stdout.strip())
    json.dump(texts, open('src/text_pacoca.json', 'w'), ensure_ascii=False, indent=1)
    for k, a, b in BLEEPS:
        subprocess.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)
