"""Posting nº 15 "Tio Jorge no Grupo" (New Year's Eve, 2026-12-20): cut the one-take-per-character ElevenLabs takes
(flow Vqk6oaJk1fe7gpU1sCh2, 590 + 108 credits) into one wav per line. Keys TJ-*. Each cut ends 0.15 s after its last word,
but never closer than 0.1 s to the next word of the take.
Voices: Jorge 9fx5ISJzAHjYq5OapCRc, Marcão arl1SFcQOI9Y2XIT6S8i, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep15/<J|M|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep15/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('TJ-M01', 'M', 0.00, 3.76, 4.304, 'Jorge! Você me pediu dois mil reais no Pix?!'),
    ('TJ-J01', 'J', 0.00, 4.24, 4.80, 'Eu? Tá maluco? Eu tô aqui do teu lado, Marcão!'),
    ('TJ-M02', 'M', 4.304, 8.40, 9.024, 'Tá no teu WhatsApp: Primo, me empresta, é urgente, depois te explico.'),
    ('TJ-J02', 'J', 4.80, 8.88, 9.952, 'Eu não falo primo! Eu falo meu consagrado!'),
    ('TJ-M03', 'M', 9.024, 11.84, 12.528, 'E mandou no grupo da família também. Todo mundo recebeu.'),
    ('TJ-J03', 'J', 9.952, 13.36, 13.744, 'Ih... hoje cedo chegou um código no meu celular.'),
    ('TJ-M04', 'M', 12.528, 13.60, 14.352, 'Que código, Jorge?'),
    ('TJ-J04', 'J', 13.744, 18.32, 18.768, 'Da picanha grátis de Réveillon! Era só falar seis numerinhos!'),
    ('TJ-M05', 'M', 14.352, 17.04, 17.856, 'Você deu teu WhatsApp pra um golpista por uma picanha?!'),
    ('TJ-J05', 'J', 18.768, 21.60, 22.027, 'Dois quilos, Marcão! Dois quilos!'),
    ('TJ-M06', 'M', 17.856, 18.96, 19.504, 'Caralho, Jorge!'),
    ('TJ-J06', 'J', 22.027, 26.00, 26.48, 'Foi o Paçoca! Ele tava com meu celular! Pisou na tela!'),
    ('TJ-P01', 'P', 0.00, 8.88, 9.60, 'Eu não tenho dedo! Tenho pata! A moça ligou, chamou ele de gatinho... e ele leu o código em voz alta. Duas vezes! Pra confirmar!'),
    ('TJ-M07', 'M', 19.504, 22.00, 22.72, 'E agora quem tá conversando com a família é o golpista.'),
    ('TJ-J07', 'J', 26.48, 28.64, 29.024, 'Pelo menos ele escreve melhor que eu.'),
    ('TJ-M08', 'M', 22.72, 26.08, None, 'Jorge... a Neide mandou. Mil e quinhentos.'),
    ('TJ-J08', 'J', 29.024, 33.36, None, 'Puta que pariu! A Neide nunca me emprestou nem um isqueiro!'),
    ('TJ-P02', 'P', 9.60, 21.04, None, 'Réveillon nessa família: o golpista ganhou um Pix, e a Neide ganhou uma lição! Eu? Eu vou de branco. Pedindo pra dois mil e vinte e sete só uma coisa: menos WhatsApp nessa casa!'),
    # v2 additions (user 2026-12-20: "1 + 3 + 4"); TJ-J09 is then pause-trimmed + atempo 1.2 by hand (heard off screen, no lip sync), takes J2.mp3 / M2.mp3 (108 credits)
    ('TJ-J09', 'J2', 0.24, 7.84, 8.949, 'Um... dois... três... quatro... cinco... seis. Quer que eu repita, gatinha?'),
    ('TJ-M09', 'M2', 0.00, 4.64, None, 'Jorge... o golpista virou administrador do grupo. E te removeu.'),
    ('TJ-J10', 'J2', 8.949, 11.76, None, 'Me tiraram do grupo da minha própria família?!'),
]
BLEEPS = [('TJ-M06', 0.0, 0.55), ('TJ-J08', 0.0, 1.42)]   # "Caralho", "Puta que pariu": from the word timestamps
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
