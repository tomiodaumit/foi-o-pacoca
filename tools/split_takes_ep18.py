"""Posting nº 18 "O Ar-Condicionado" (03/01, 2026-12-21): cut the one-take-per-character ElevenLabs takes
(flow NvYWmdRcbQ2EwJa2mok5, 598 credits) into one wav per line. Keys AC-*. Each cut ends 0.15 s after its last word,
but never closer than 0.1 s to the next word of the take. After cutting, check every clip ends quiet.
Voices: Marcão arl1SFcQOI9Y2XIT6S8i, Cláudia mJ1wJlD04FRhuYGA85ME, Davi x2FgrcF9HBMCnJ36n4G6, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep18/<M|C|D|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep18/'
# key, take, first-word start, last-word end, next word's start in the take (None = end of take), text
CUTS = [
    ('AC-M01', 'M', 0.00, 3.20, 4.208, 'Bom dia, família! Que calorzinho gostoso, hein?'),
    ('AC-C01', 'C', 0.00, 4.92, 5.44, 'Gostoso? Tá quarenta graus, Marcão. O ar-condicionado novo morreu.'),
    ('AC-D01', 'D', 0.00, 5.20, 5.744, 'Mãe, eu tô derretendo, porra. Eu grudei no sofá. Literalmente.'),
    ('AC-M02', 'M', 4.208, 7.76, 7.893, 'Deve ser defeito de fábrica. Esses aparelhos de hoje em dia...'),
    ('AC-C02', 'C', 5.44, 9.36, 10.032, 'Defeito? Ele tem uma semana! E chegou isso aqui.'),
    ('AC-D02', 'D', 5.744, 10.16, 10.704, 'Oitocentos e noventa?! Pai, isso é mais que o meu salário.'),
    ('AC-M03', 'M', 7.893, 8.96, 9.568, 'Que salário, Davi?'),
    ('AC-C03', 'C', 10.032, 13.60, 14.048, 'Alguém mexeu no controle. Tava marcando dezesseis graus.'),
    ('AC-M04', 'M', 9.568, 14.84, 15.184, 'Dezesseis? Eu não. Eu sou um homem de vinte e quatro graus. Econômico.'),
    ('AC-C04', 'C', 14.048, 15.28, 16.08, 'Então quem foi, Marcão?'),
    ('AC-M05', 'M', 15.184, 17.84, 18.384, 'Foi o Paçoca! Ele deitou em cima do controle!'),
    ('AC-P01', 'P', 0.00, 7.84, 8.448, 'Toda noite, meia-noite, ele bota em dezesseis! E dorme de cobertor, meia e touca! Tem pinguim naquele quarto!'),
    ('AC-C05', 'C', 16.08, 18.88, 19.264, 'De cobertor, Marcão? Em janeiro?!'),
    ('AC-M06', 'M', 18.384, 21.08, 21.424, 'É que cobertor sem frio não tem graça, amor!'),
    ('AC-D03', 'D', 10.704, 12.72, None, 'Pai, o técnico mandou mensagem.'),
    ('AC-M07', 'M', 21.424, 24.12, 24.528, 'Pô... pelo menos ele morreu fazendo o que amava.'),
    ('AC-C06', 'C', 19.264, 25.40, 25.904, 'Oitocentos e noventa reais! Puta que pariu! Esse mês você dorme no ventilador.'),
    ('AC-M08', 'M', 24.528, 26.48, None, 'Amor... e o cobertor?'),
    ('AC-C07', 'C', 25.904, 27.68, None, 'Pode levar. Pra varanda.'),
    ('AC-P02', 'P', 8.448, 15.92, None, 'Dezesseis graus, oitocentos e noventa reais e o Marcão na varanda! Eu? Eu já achei o lugar mais fresco da casa!'),
]
BLEEPS = [('AC-D01', 1.60, 2.02), ('AC-C06', 2.33, 3.60)]   # "porra"; "Puta que pariu" (read off the clips' loudness)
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
