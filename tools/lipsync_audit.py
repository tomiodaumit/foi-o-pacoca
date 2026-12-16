"""Lip-sync audit: for each line, how often the mouth is open exactly when the audio is loud, and the best lag.
Flags lines under 0.70 agreement or with |lag| >= 2 frames. usage: python3 tools/lipsync_audit.py EP5"""
import json, sys, subprocess, numpy as np
V = json.load(open('src/visemes.json'))
def rms(path, fps=30):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(float); n = 16000 // fps
    return np.array([np.sqrt((x[i * n:(i + 1) * n] ** 2).mean()) for i in range(len(x) // n)])
for k in sorted(k for k in V if k.startswith(sys.argv[1] + '-')):
    o = np.array([c not in 'AX' for c in V[k]]).astype(float); r = rms(f'public/audio/pacoca_raw/{k}.wav')
    s = (r > r.max() * 0.12).astype(float); n = min(len(o), len(s))
    sc = lambda L: (o[max(0, L):n + min(0, L)] == s[max(0, -L):n - max(0, L)]).mean()
    best = max(range(-8, 9), key=sc); a = sc(0)
    print(k, 'agree %.2f' % a, 'lag', best, '<-- FIX' if a < 0.70 or abs(best) >= 2 else '')


def energy_visemes(k):
    """mouth from the audio level: closed in silence, B/C/D by loudness (used for lines the aligner got wrong)"""
    r = rms(f'public/audio/pacoca_raw/{k}.wav'); r = np.convolve(r, np.ones(2) / 2, 'same'); mx = r.max()
    v = ''.join('X' if q < 0.12 * mx else 'B' if q < 0.35 * mx else 'C' if q < 0.6 * mx else 'D' for q in r)
    return v + 'X' * max(0, len(V[k]) - len(v))


if len(sys.argv) > 2 and sys.argv[2] == '--fix':
    for k in sys.argv[3].split(','):
        V[k] = energy_visemes(k)
    json.dump(V, open('src/visemes.json', 'w')); print('fixed', sys.argv[3])
