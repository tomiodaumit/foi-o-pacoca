"""Debug video for a lip-sync track: a simple placeholder mouth for each of the 9 shapes,
the shape letter, and the word being spoken, over the clip's audio.
usage: python3 tools/lipsync_test.py <clip.wav> "<script text>" <out.mp4>
"""
import sys, os, re, subprocess, unicodedata
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import cairocffi as cairo
from pocketsphinx import Decoder
import visemes_pt as P, visemes as V

wav, text, out = sys.argv[1:4]
W, H, FPS = 720, 720, V.FPS
raw = V.pcm(wav)
n = int(len(raw) / 2 / V.SR * FPS) + 1

# word timings (same alignment as visemes_pt, kept per word)
d = Decoder(samprate=V.SR, bestpath=False, beam=1e-100, wbeam=1e-80, pbeam=1e-100)
ws = P.words_for(text, d)
orig = [w for w in re.findall(r"[^\W\d_]+", text) if P.to_arpa(P.ipa(w.lower()))]
d.set_align_text(' '.join(ws))
d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
d.set_alignment()
d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
words, phones, k = [], [], 0
for wd in d.get_alignment():
    ph = list(wd)
    for p in ph:
        phones.append((p.name, p.start / 100, (p.start + p.duration) / 100))
    if wd.name.startswith('pt_') and k < len(orig):
        words.append((orig[k], wd.start / 100, (wd.start + wd.duration) / 100)); k += 1

# track exactly like visemes_pt (incl. loudness safety net)
import lips, numpy as np
trk = list(V.track(phones, n))
e = lips.env(wav); e = np.clip(e / np.percentile(e, 95), 0, 1)
for i in range(min(n, len(e))):
    if trk[i] == 'X' and e[i] > 0.2:
        trk[i] = 'D' if e[i] > 0.6 else 'C'

LABEL = {'A': 'M B P (fechada)', 'B': 'S T I (dentes)', 'C': 'E (aberta)', 'D': 'A (bem aberta)',
         'E': 'O / R (redonda)', 'F': 'U (biquinho)', 'G': 'F V', 'H': 'L (língua)', 'X': 'descanso'}
# (width, height) of the open mouth, teeth?, tongue?
SHAPE = {'A': (150, 6, 0, 0), 'B': (170, 40, 1, 0), 'C': (160, 70, 1, 0), 'D': (180, 130, 1, 1),
         'E': (110, 110, 0, 1), 'F': (60, 60, 0, 0), 'G': (150, 30, 2, 0), 'H': (150, 80, 1, 2), 'X': (130, 10, 0, 0)}

fr_dir = '/tmp/lst_frames'; os.makedirs(fr_dir, exist_ok=True)
for f in os.listdir(fr_dir): os.remove(os.path.join(fr_dir, f))
for i in range(n):
    t = i / FPS; s = trk[i]
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(surf)
    c.set_source_rgb(0.98, 0.93, 0.78); c.paint()
    # face
    c.arc(W / 2, 330, 230, 0, 6.2832); c.set_source_rgb(0.86, 0.62, 0.36); c.fill_preserve()
    c.set_line_width(10); c.set_source_rgb(0.1, 0.07, 0.05); c.stroke()
    for ex in (W / 2 - 80, W / 2 + 80):
        c.arc(ex, 270, 22, 0, 6.2832); c.set_source_rgb(0.1, 0.07, 0.05); c.fill()
    # mouth
    mw, mh, teeth, tongue = SHAPE[s]; cx, cy = W / 2, 420
    c.save(); c.translate(cx, cy); c.scale(mw / 2, max(mh, 4) / 2); c.arc(0, 0, 1, 0, 6.2832); c.restore()
    c.set_source_rgb(0.35, 0.05, 0.08); c.fill_preserve(); c.set_line_width(8); c.set_source_rgb(0.1, 0.07, 0.05); c.stroke()
    if teeth == 1 and mh > 20:
        c.rectangle(cx - mw * 0.32, cy - mh / 2 + 4, mw * 0.64, min(18, mh * 0.35)); c.set_source_rgb(1, 1, 1); c.fill()
    if teeth == 2:  # top teeth on lower lip
        c.rectangle(cx - mw * 0.3, cy - 4, mw * 0.6, 16); c.set_source_rgb(1, 1, 1); c.fill()
    if tongue and mh > 40:
        ty = cy + mh * 0.18 if tongue == 1 else cy - mh * 0.15
        c.save(); c.translate(cx, ty); c.scale(mw * 0.28, mh * 0.2); c.arc(0, 0, 1, 0, 6.2832); c.restore()
        c.set_source_rgb(0.9, 0.4, 0.45); c.fill()
    c.select_font_face('DejaVu Sans', 0, 1); c.set_source_rgb(0.1, 0.07, 0.05)
    c.set_font_size(54); c.move_to(30, 70); c.show_text(s)
    c.set_font_size(30); c.move_to(80, 66); c.show_text(LABEL[s])
    cur = [w for w, a, b in words if a <= t < b]
    c.set_font_size(64); txt = cur[0] if cur else ''
    ext = c.text_extents(txt); c.move_to(W / 2 - ext[2] / 2, 670); c.show_text(txt)
    c.set_font_size(22); c.move_to(W - 110, 40); c.show_text(f'{t:5.2f}s')
    surf.write_to_png(f'{fr_dir}/{i:05d}.png')

subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{fr_dir}/%05d.png', '-i', wav,
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-preset', 'veryfast', '-c:a', 'aac',
                '-shortest', out], check=True)
print('words:', ' '.join(f'{w}@{a:.2f}' for w, a, b in words))
print('wrote', out)
