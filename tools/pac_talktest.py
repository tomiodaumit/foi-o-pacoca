"""Quick talking test for the Paçoca puppet (no Remotion): two shots with a 0.2 s dissolve.
usage: python3 tools/pac_talktest.py <clip key> <cut seconds> <expr1> <expr2> <out.mp4> [char: pac/mae]"""
import sys, json, os, subprocess, cv2, numpy as np
key, cut, e1, e2, out = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5]
CH = sys.argv[6] if len(sys.argv) > 6 else 'pac'
VIS = json.load(open('src/visemes.json'))[key]
FPS, W, H = 30, 1080, 1080
wav = f'public/audio/pacoca/{key}.wav'
cache = {}
def head(e, v):
    k = (e, v)
    if k not in cache:
        im = cv2.imread(f'public/kit2/talk_{CH}3h_{e}_{v}.png', cv2.IMREAD_UNCHANGED); cache[k] = im
    return cache[k]
bg = np.zeros((H, W, 3), np.uint8); bg[:] = (120, 190, 240)            # warm wall (BGR)
cv2.rectangle(bg, (0, int(H * 0.78)), (W, H), (60, 110, 170), -1)        # floor/sofa band
def shot(e, v, t0, t, z0):
    h = head(e, v); s = z0 * (1 + 0.04 * (t - t0))                       # slow push-in
    hw = int(h.shape[1] * s * 2.2); hh = int(h.shape[0] * s * 2.2)
    hs = cv2.resize(h, (hw, hh), interpolation=cv2.INTER_AREA)
    f = bg.copy(); x = (W - hw) // 2; y = int(H * 0.52 - hh * 0.5)
    a = hs[..., 3:4].astype(np.float32) / 255
    ys, xs = max(0, y), max(0, x); ye, xe = min(H, y + hh), min(W, x + hw)
    sub = hs[ys - y:ye - y, xs - x:xe - x]; aa = a[ys - y:ye - y, xs - x:xe - x]
    f[ys:ye, xs:xe] = (sub[..., :3] * aa + f[ys:ye, xs:xe] * (1 - aa)).astype(np.uint8)
    return f
n = len(VIS)
os.makedirs('/tmp/pt_frames', exist_ok=True)
for i in range(n):
    t = i / FPS; v = VIS[i]
    if t < cut:
        f = shot(e1, v, 0, t, 1.0)
    else:
        f = shot(e2, v, cut, t, 1.2)
        d = (t - cut) / 0.2
        if d < 1:
            f = cv2.addWeighted(shot(e1, v, 0, t, 1.0), 1 - d, f, d, 0)
    cv2.imwrite(f'/tmp/pt_frames/{i:05d}.jpg', f, [cv2.IMWRITE_JPEG_QUALITY, 92])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', '/tmp/pt_frames/%05d.jpg', '-i', wav,
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-tune', 'animation', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-shortest', out], check=True)
print('wrote', out, n, 'frames')
