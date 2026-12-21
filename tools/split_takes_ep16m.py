"""Posting nº 16 "Mensagem da Meia-Noite" (01/01, 2026-12-21; replaces the set-aside "Pote de Sorvete"): cut the
one-take-per-character ElevenLabs takes (flow seCPQ8pdxS120wAKIBPA, 465 credits) into one wav per line. Keys MM-*.
Each cut ends 0.15 s after its last word, but never closer than 0.1 s to the next word of the take.
Voices: Bia S3QfEthxt8rXchPWLdcC, Davi x2FgrcF9HBMCnJ36n4G6, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep16b/<B|D|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep16b/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('MM-B01', 'B', 0.00, 2.30, 2.56, 'Não. Não. NÃO!'),
    ('MM-D01', 'D', 0.16, 4.32, 4.88, 'Bia, é primeiro de janeiro. Por que você tá gritando?'),
    ('MM-B02', 'B', 2.56, 6.507, 7.20, 'Eu mandei mensagem pro Rodrigo. À meia-noite.'),
    ('MM-D02', 'D', 4.88, 7.72, 8.16, 'O Rodrigo do Uber? O da tarifa dinâmica?'),
    ('MM-B03', 'B', 7.20, 12.56, 13.28, 'Olha o que eu escrevi: Feliz Ano Novo... saudade de nós. Com coração!'),
    ('MM-D03', 'D', 8.16, 12.04, 12.72, 'E mandou selfie. Bia, você tá vesga nessa foto.'),
    ('MM-B04', 'B', 13.28, 17.68, 18.512, 'Vou apagar! ... Apagar para mim?! Cadê o apagar para todos?!'),
    ('MM-D04', 'D', 12.72, 15.24, 15.68, 'Passou de uma hora, já era. Ele já viu.'),
    ('MM-B05', 'B', 18.512, 19.92, 20.304, 'Puta que pariu.'),
    ('MM-D05', 'D', 15.68, 18.00, 18.40, 'Caralho... ele tá digitando.'),
    ('MM-B06', 'B', 20.304, 23.40, 23.76, 'Foi o Paçoca! Ele pisou no meu celular!'),
    ('MM-P01', 'P', 0.00, 7.84, 8.608, 'Eu tava dormindo! Ela escreveu quatro vezes, apagou quatro vezes, tirou onze selfies... e mandou a pior!'),
    ('MM-D06', 'D', 18.40, 20.24, 20.633, 'Bia... ele respondeu.'),
    ('MM-B07', 'B', 23.76, 26.40, 27.12, 'Lê. Não, não lê! ... Lê.'),
    ('MM-D07', 'D', 20.633, 21.52, None, 'Quem é?'),
    ('MM-B08', 'B', 27.12, 29.76, None, 'Ele... apagou meu número?!'),
    ('MM-P02', 'P', 8.608, 18.08, None, 'Ano novo, vida nova: o Rodrigo já seguiu em frente. A Bia vai precisar do ano inteiro! Eu? Minha resolução é dormir longe de quem tem celular!'),
]
# MM-B01: ElevenLabs put the last "NÃO!" ending at 1.76 s, but the shout really runs to ~2.32 s (read off the take's loudness):
# the v1–v4 cut ended mid-word (user: "Bia's last 'não' was cut off"). Check every clip's last 80 ms is quiet.
BLEEPS = [('MM-B05', 0.0, 1.24), ('MM-D05', 0.0, 1.08)]   # "Puta que pariu", "Caralho": from the word timestamps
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
