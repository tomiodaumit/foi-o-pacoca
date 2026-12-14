"""Bake a 1 kHz bleep over [a,b] seconds of a clean clip.
usage: python3 tools/bake_bleep.py <raw.wav> <out.wav> <clip-id> a b
Also records the span in src/bleeps.json and masks the word in src/captions.json."""
import sys, json, numpy as np, scipy.io.wavfile as w
src, dst, cid, a, b = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
sr, x = w.read(src); x = x.astype(np.float32) / 32768
i0, i1 = int(a * sr), int(b * sr); n = i1 - i0
tone = 0.35 * np.sin(2 * np.pi * 1000 * np.arange(n) / sr)
f = int(0.005 * sr); env = np.ones(n); env[:f] = np.linspace(0, 1, f); env[-f:] = np.linspace(1, 0, f)
x[i0:i1] = x[i0:i1] * (1 - env) + tone * env
w.write(dst, sr, (np.clip(x, -1, 1) * 32767).astype(np.int16))
B = json.load(open('src/bleeps.json')); B[cid] = [[a, b]]; json.dump(B, open('src/bleeps.json', 'w'), indent=1)
C = json.load(open('src/captions.json'))
for t in C.get(cid, []):
    if t[1] < b and t[2] > a: t[0] = '#$%!' + (',' if t[0].endswith(',') else '')
json.dump(C, open('src/captions.json', 'w')); print('bleeped', cid, a, b)
