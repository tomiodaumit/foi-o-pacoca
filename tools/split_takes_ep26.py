"""nº 26 "A Dieta da Bia" (11/01, 2026-12-31): cut the one-take-per-character ElevenLabs takes
(flow fRdSdXSQExLSWF2EDEWU, 749 credits) into one wav per line. Keys DB-*. Cuts sit in the middle of the real silence
between lines (word timestamps run late), every clip fades out.
Voices: Bia S3QfEthxt8rXchPWLdcC, Davi x2FgrcF9HBMCnJ36n4G6, Paçoca rNNT4bjZrU5AEFnkWCUO (0.4 / 0.75).
Takes in /home/claude/takes_ep26/<B|D|P>.mp3."""
import json, subprocess
T = '/home/claude/takes_ep26/'
# key, take, cut start, cut end (both in the take), text
CUTS = [
    ('DB-B01', 'B', 0.000, 6.000, 'Gente, hoje começa a nova Bia. Detox! Sete dias só de suco verde.'),
    ('DB-D01', 'D', 0.000, 3.940, 'Sete dias? A dieta do pai durou até as três da manhã.'),
    ('DB-B02', 'B', 6.560, 11.660, 'Eu comprei uma centrífuga profissional. Seiscentos reais. Em dez vezes.'),
    ('DB-D02', 'D', 4.240, 7.180, 'Uau. Saudável e endividada.'),
    ('DB-B03', 'B', 12.240, 15.660, 'Cadê ela, Davi? Eu deixei aqui na mesa.'),
    ('DB-D03', 'D', 7.560, 10.080, 'Centrífuga? Que centrífuga? Nunca vi.'),
    ('DB-B04', 'B', 16.120, 19.000, 'Ué... por que tá cheirando a cachaça e limão?'),
    ('DB-D04', 'D', 10.360, 13.320, 'Deve ser o detox. Tá saindo pelos poros.'),
    ('DB-B05', 'B', 19.440, 23.080, 'Porra, Davi! Tem açúcar. E um guarda-chuvinha.'),
    ('DB-D05', 'D', 13.580, 16.100, 'Foi o Paçoca! Ele lambeu a centrífuga!'),
    ('DB-P01', 'P', 0.000, 11.000, 'Eu não lambi nada! O Davi passou a madrugada aqui na laje fazendo caipirinha na centrífuga da Bia. Quarenta copos, a dez reais cada! Ele chamou de... Caipi Detox!'),
    ('DB-B06', 'B', 23.400, 24.940, 'Caipi Detox?!'),
    ('DB-D06', 'D', 16.300, 19.660, 'É de limão, Bia! Limão é fruta. Tem vitamina C.'),
    ('DB-B07', 'B', 25.300, 28.960, 'Você vendeu caipirinha na minha centrífuga e não me deu nada?!'),
    ('DB-D07', 'D', 19.820, 22.300, 'Calma! Eu paguei a primeira parcela.'),
    ('DB-B08', 'B', 29.200, 32.740, 'Sessenta reais. Você faturou quatrocentos!'),
    ('DB-D08', 'D', 22.560, 26.620, 'Tem os custos, Bia. Gelo, cachaça, guarda-chuvinha...'),
    ('DB-B09', 'B', 33.080, 34.500, '...Sobrou alguma?'),
    ('DB-D09', 'D', 26.760, 28.400, 'Uma. Guardei pra você.'),
    ('DB-B10', 'B', 34.840, 40.160, 'Puta que pariu, que caipirinha boa. O detox começa segunda.'),
    ('DB-P02', 'P', 11.640, 16.960, 'Eu? Eu tomei o suco verde que ela fez ontem. Agora eu sou o único fitness dessa casa!'),
]
BLEEPS = [('DB-B05', 0.03, 0.42), ('DB-B10', 0.03, 0.82)]   # "Porra"; "Puta que pariu" (read off the clips' loudness)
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
