"""Rebuild a final from the raw render, swapping in re-rendered frames (tools/rerender.mjs) for the
renderer-bug frames. Frames stay in the render's own pixel format the whole way (yuvj420p, full range):
no RGB round trip, so no colour shift. Then encodes the final (crf 16, medium, tune animation, aac; was crf 23 until 2026-12-08: small details looked blocky) like fix2.py did.
usage: python3 tools/splice.py raw.mp4 fixdir final.mp4 20,43,77"""
import subprocess, sys, os
import numpy as np

raw, fixdir, out, lst = sys.argv[1:5]
bad = [int(x) for x in lst.split(',') if x]
W, H = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', raw],
                               capture_output=True, text=True).stdout.strip().strip(',').split(',')[:2])
PF = 'yuvj420p'
size = W * H * 3 // 2


def one(path):
    b = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', PF, '-'], capture_output=True).stdout
    assert len(b) >= size, path
    return b[:size]


def tiled(b):  # same test as tools/tiles.py, on the luma plane
    y = np.frombuffer(b[:W * H], np.uint8).reshape(H, W)[::10, ::10].astype(np.float32)
    h, w = y.shape
    s = min(min(np.abs(y[:-P] - y[P:]).mean() for P in range(h // 6, h // 2 + 1, 2)),
            min(np.abs(y[:, :-P] - y[:, P:]).mean() for P in range(w // 6, w // 2 + 1, 2))) / (y.std() + 1)
    return s < 0.05  # broken frames are exact copies (score ~0.01)


rep = {}
for k in bad:
    b = one(f'{fixdir}/f{k}.mp4')
    if tiled(b):
        sys.exit(f'frame {k}: the re-render is broken too, re-render it again')
    rep[k] = b
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', raw, '-f', 'rawvideo', '-pix_fmt', PF, '-'], stdout=subprocess.PIPE)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', PF, '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', raw,
                        '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-tune', 'animation', '-crf', '16', '-pix_fmt', PF,
                        '-color_range', 'pc', '-colorspace', 'bt470bg', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
n = 0
while True:
    b = dec.stdout.read(size)
    if len(b) < size:
        break
    enc.stdin.write(rep.get(n, b)); n += 1
enc.stdin.close(); enc.wait(); dec.wait()
print(os.path.basename(out), 'frames', n, 'replaced', sorted(rep))
