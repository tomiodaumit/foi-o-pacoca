"""Posting nº 14 "Amigo Secreto" (replaces the archived "Camisa da Sorte"): cut the one-take-per-character ElevenLabs takes
(flow oTnpy7eDUQ59gzuADn05, 650 credits, 2026-12-20) into one wav per line. Keys AS-*. Each cut ends 0.15 s after its
last word, but never closer than 0.1 s to the next word of the take.
Voices: Cláudia mJ1wJlD04FRhuYGA85ME, Neide z67SZHTKbUky674hbPjW, Marcão arl1SFcQOI9Y2XIT6S8i, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep14b/<C|N|M|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep14b/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('AS-N01', 'N', 0.00, 4.88, 5.84, 'Ai, perfume! Ué... Marcão, isso aqui é o MEU presente!'),
    ('AS-M01', 'M', 0.00, 3.04, 4.192, 'É seu, sim. Eu te tirei. Feliz Natal!'),
    ('AS-N02', 'N', 5.84, 12.56, 13.312, 'Não! É o perfume que EU te dei ano passado! Tem até o meu bilhetinho: Pro Marcão, com carinho, Neide!'),
    ('AS-M02', 'M', 4.192, 8.08, 8.48, 'Perfume é tudo igual, Neide. Cheira a... perfume.'),
    ('AS-C01', 'C', 0.00, 3.60, 4.704, 'Marcão. Você deu pra Neide o presente que a Neide te deu?'),
    ('AS-M03', 'M', 8.48, 11.68, 12.16, 'Dei com amor! Amor reciclado ainda é amor!'),
    ('AS-N03', 'N', 13.312, 16.24, 16.784, 'Ele nem tirou o plástico, Cláudia! Tá lacrado!'),
    ('AS-M04', 'M', 12.16, 15.12, 15.52, 'Lacrado é conservado! É sinal de respeito!'),
    ('AS-C02', 'C', 4.704, 7.52, 8.928, 'E o meu, Marcão? Você me deu uma panela.'),
    ('AS-M05', 'M', 15.52, 17.92, 18.384, 'Uma panela linda. Antiaderente.'),
    ('AS-C03', 'C', 8.928, 12.48, 13.632, 'Com o adesivo Parabéns pelo chá de panela, Simone.'),
    ('AS-M06', 'M', 18.384, 19.20, 19.653, 'Quem é Simone?'),
    ('AS-N04', 'N', 16.784, 19.28, 19.888, 'A filha da vizinha! Que casou em março!'),
    ('AS-C04', 'C', 13.632, 15.92, 16.672, 'Marcão, que porra é essa?'),
    ('AS-M07', 'M', 19.653, 22.00, 22.40, 'Foi o Paçoca! Ele que trocou os papéis!'),
    ('AS-P01', 'P', 0.00, 7.92, 8.92, 'Eu não tenho polegar! Mas eu sei onde fica a gaveta! Debaixo da cama tem uma gaveta inteira de presente pra repassar. Com etiqueta!'),
    ('AS-C05', 'C', 16.672, 20.48, 21.44, 'Debaixo da cama? Abre essa gaveta. Agora.'),
    ('AS-M08', 'M', 22.40, 25.36, 25.68, 'Amor, isso é... um estoque de emergência!'),
    ('AS-N05', 'N', 19.888, 24.32, None, 'Tem um aqui: Cláudia, aniversário. É um sabonete de hotel!'),
    ('AS-C06', 'C', 21.44, 23.44, None, 'Puta que pariu, Marcão.'),
    ('AS-M09', 'M', 25.68, 28.16, None, 'Do hotel bom, amor! Cinco estrelas!'),
    ('AS-P02', 'P', 8.92, 18.72, None, 'Amigo secreto nessa casa é assim: ninguém sabe quem tirou, mas todo mundo sabe quem reciclou! Eu? Eu ganhei o laço. E tô usando!'),
]
BLEEPS = [('AS-C04', 0.98, 1.34), ('AS-C06', 0.0, 1.34)]   # "porra", "Puta que pariu": read off the clips' loudness (20 ms frames)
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
