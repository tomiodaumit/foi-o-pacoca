"""Find renderer-bug frames (the picture repeated as a grid of stacked copies) by their pattern alone,
no matter what the neighbouring frames look like (dissolves, cuts, runs of 2+).
usage: python3 tools/tiles.py video.mp4  -> prints frame numbers, one line, comma separated"""
import subprocess, sys
import numpy as np

p = sys.argv[1]
W, H = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p],
                               capture_output=True, text=True).stdout.strip().strip(',').split(',')[:2])
w, h = (108, 192) if H > W else (192, 108)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'scale={w}:{h}', '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
F = np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(np.float32)
# self-similarity at the shifts the bug produces (copies stacked every 1/5 of the height, side by side)
def score(f, P, axis):
    a = f[:-P] if axis == 0 else f[:, :-P]
    b = f[P:] if axis == 0 else f[:, P:]
    return np.abs(a - b).mean() / (f.std() + 1)
# vertical videos tile in fifths, horizontal ones in thirds: test both directions over a wide range of spacings
best = np.array([min(min(score(f, P, 0) for P in range(h // 6, h // 2 + 1, 2)), min(score(f, P, 1) for P in range(w // 6, w // 2 + 1, 2))) for f in F])
med = np.median(best)
cand = [i for i, s in enumerate(best) if s < 0.08]
# a real glitch also jumps away from the frames around it; flat or repetitive scenes (the route map) don't.
# check each run of candidates (<= 4 frames) against the frame just before and just after it
bad, i = [], 0
D = lambda a, b: float(np.abs(F[a] - F[b]).mean())
while i < len(cand):
    j = i
    while j + 1 < len(cand) and cand[j + 1] == cand[j] + 1:
        j += 1
    a, b = cand[i], cand[j]
    if b - a < 6 and a > 0 and b + 1 < len(F) and D(a - 1, a) > 2 and D(b, b + 1) > 2:
        bad += list(range(a, b + 1))
    i = j + 1
print(','.join(map(str, bad)))
print(f'{len(bad)} tiled frames of {len(F)} (median score {med:.3f})', file=sys.stderr)
