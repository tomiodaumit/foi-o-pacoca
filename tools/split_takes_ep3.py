"""Ep. 3 "O Flanelinha": cut the one-take-per-character ElevenLabs takes (flow girkEpnEXMilKv9HkC1u, 589 credits,
2026-12-17) into one wav per line, from the ElevenLabs word timestamps. Same processing as split_takes_ep11.py:
atempo 1.06, leading/trailing silence stripped, mono 44.1 kHz, into public/audio/pacoca(_raw) + src/text_pacoca.json.
Voices: Jurandir V9xBlyyW7i9KlmQQjzFh (designed, user pick "voz 3"), Marcão arl1SFcQOI9Y2XIT6S8i,
Paçoca rNNT4bjZrU5AEFnkWCUO (stability 0.4, similarity 0.75)."""
import json, subprocess
T = '/home/claude/takes_ep3/'
CUTS = [
    ('EP3-J01', 'Jurandir', 0.00, 3.04, 'Pode encostar, patrão! Pode encostar! Tô de olho!'),
    ('EP3-M01', 'Marcao', 0.00, 2.05, 'De olho em quê? A rua é pública.'),
    ('EP3-J02', 'Jurandir', 3.84, 6.72, 'Pública é. Vigiada, só por mim.'),
    ('EP3-M02', 'Marcao', 3.92, 7.89, 'Eu não vou pagar dez reais pra parar na rua que eu pago IPTU.'),
    ('EP3-J03', 'Jurandir', 7.57, 10.24, 'Então cinco, e eu olho só o lado do motorista.'),
    ('EP3-M03', 'Marcao', 9.48, 13.60, 'Nem cinco, nem dez. Vamo, Paçoca. Cerveja gelada me espera.'),
    ('EP3-J04', 'Jurandir', 10.87, 13.36, 'Vai com Deus, patrão! Deus olha de graça!'),
    ('EP3-M04', 'Marcao', 15.20, 19.04, 'Duzentos e noventa e três reais?! Você não tava de olho, porra?'),
    ('EP3-J05', 'Jurandir', 13.99, 19.48, 'Tava. Vi o guarda chegar, vi ele escrever, vi ele tirar foto. Até fiz pose.'),
    ('EP3-M05', 'Marcao', 20.48, 21.36, 'E não me avisou?'),
    ('EP3-J06', 'Jurandir', 19.84, 22.40, 'Aviso é com os dez reais, patrão. Tá na tabela.'),
    ('EP3-M06', 'Marcao', 22.96, 30.32, 'Então quem me fez parar na frente da placa? ... Foi o Paçoca! Ele parou pra fazer xixi e eu parei junto!'),
    ('EP3-P01', 'Pacoca', 0.00, 4.69, 'Eu fiz xixi na placa de "proibido estacionar". Achei que era um recado bem claro.'),
    ('EP3-M07', 'Marcao', 31.04, 33.92, 'Pronto. Dez reais. Agora olha direito.'),
    ('EP3-J07', 'Jurandir', 22.96, 25.12, 'Agora sim, tô de olho, patrão.'),
    ('EP3-M08', 'Marcao', 35.28, None, 'Ah, vai tomar no cu!'),
    ('EP3-J08', 'Jurandir', 25.68, None, 'Ih, o guincho é outro serviço. Vinte.'),
    ('EP3-P02', 'Pacoca', 6.48, None, 'Duzentos e noventa e três de multa pra economizar dez. Esse é o Marcão. Eu? Fiz xixi no pneu do guincho. Agora a gente tá quite.'),
]
texts = json.load(open('src/text_pacoca.json'))
for key, take, a, b, text in CUTS:
    src = T + take + '.mp3'
    a = max(0.0, a - 0.1)
    trim = ['-ss', f'{a:.3f}'] + (['-to', f'{b + 0.15:.3f}'] if b else [])
    for d in ('public/audio/pacoca', 'public/audio/pacoca_raw'):
        af = 'atempo=1.06,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', *trim, '-i', src, '-af', af, '-ac', '1', '-ar', '44100', f'{d}/{key}.wav'], check=True)
    texts[key] = text
    print(key, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'public/audio/pacoca/{key}.wav'], capture_output=True, text=True).stdout.strip())
json.dump(texts, open('src/text_pacoca.json', 'w'), ensure_ascii=False, indent=1)

# bleeps (amp 0.2): Marcão "porra" (M04, word 18.76-19.04) and "cu" (M08, word 36.32-36.88);
# windows read off the clips' own loudness (20 ms frames)
for k, a, b in [('EP3-M04', 3.33, 3.66), ('EP3-M08', 1.06, 1.32)]:
    subprocess.run(['python3', 'tools/bake_bleep.py', f'public/audio/pacoca_raw/{k}.wav', f'public/audio/pacoca/{k}.wav', k, str(a), str(b), '0.2'], check=True)

# v3 (user 2026-12-17: "long pause between Marcão and Jurandir" at 0:39): M06's own take holds a 1.34 s silence
# before "Foi o Paçoca!" (1.94-3.28 s of the clip); keep 0.35 s of it
for d in ('public/audio/pacoca', 'public/audio/pacoca_raw'):
    f = f'{d}/EP3-M06.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-filter_complex',
                    '[0]atrim=0:2.29,asetpts=PTS-STARTPTS[a];[0]atrim=3.28,asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1',
                    '/tmp/m06.wav'], check=True)
    subprocess.run(['mv', '/tmp/m06.wav', f], check=True)
