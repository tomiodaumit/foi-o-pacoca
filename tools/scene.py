"""Lightweight shot renderer for Foi o Paçoca tests (2026-12-14). Vertical 1080x1920, 30 fps.
World = the vertical set (944x1680). Each shot: camera (centre + zoom, slow push-in), characters as puppet frames
(only the mouth changes, from src/visemes.json), audio clips placed on the timeline.
Transitions into a shot: 'glide' (same character + same set: eased camera move, 0.35 s) or 'dissolve' (0.2 s).
usage: python3 tools/scene.py <scene name> <out.mp4>   (scenes defined in SCENES below)"""
import json, os, sys, subprocess, cv2, numpy as np

FPS, OW, OH = 30, 1080, 1920
VIS = json.load(open('src/visemes.json'))
_cache = {}


def img(p):
    if p not in _cache:
        im = cv2.imread(p, cv2.IMREAD_UNCHANGED)
        if im.shape[2] == 3: im = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA)
        _cache[p] = im
    return _cache[p]


def ease(u):
    u = min(max(u, 0), 1); return u * u * (3 - 2 * u)


class Char:
    """talk entries: (char, clip key, timeline time where the clip segment starts, segment start, segment end).
    a puppet on the set. frame path: public/kit2/talk_<c>3f<pose>_<expr>_<V>.png. (x, y) = world position of the
    bottom centre of the figure's bounding box, h = height in world px."""
    def __init__(self, c, pose, expr, x, y, h, flip=False, shadow=None, blink=None):
        self.c, self.pose, self.expr, self.x, self.y, self.h, self.flip = c, pose, expr, x, y, h, flip
        self.blink = blink            # expr name of the closed-eyes head: swapped in for ~0.13 s every ~3-4 s
        self.shadow = shadow          # (width, height) of a soft contact shadow under the figure, world px
        a = img(self.path('X'))[..., 3] > 128
        ys = np.nonzero(a.any(1))[0]; xs = np.nonzero(a.any(0))[0]
        self.bb = (xs.min(), ys.min(), xs.max(), ys.max())

    def path(self, v, expr=None):
        return f'public/kit2/talk_{self.c}3f{self.pose}_{expr or self.expr}_{v}.png'

    def blinking(self, t):
        """steady, natural-looking blink rhythm per character (different period/phase per name, every 4th one double)"""
        if not self.blink: return False
        k = sum(map(ord, self.c)); per = 3.0 + (k % 7) * 0.18; ph = (t + (k % 11) * 0.37) % (per * 4)
        return any(ph % per < 0.13 if i < 3 else (0 <= ph - 3 * per < 0.13 or 0.3 <= ph - 3 * per < 0.43)
                   for i in [int(ph // per)])

    def place(self):
        x0, y0, x1, y1 = self.bb; s = self.h / (y1 - y0)
        sx = -s if self.flip else s
        cx = (x0 + x1) / 2
        # world = s * (p - (cx, y1)) + (x, y)
        return np.array([[sx, 0, self.x - sx * cx], [0, s, self.y - s * y1]], np.float32)

    def head_world(self, frac=0.82):
        """world point near the face (for framing close-ups)"""
        return self.x, self.y - self.h * frac



_fitc = {}


def fit(c, pose, e, x, y, h, ref_pose, **kw):
    """a Char that keeps the same FEET spot and body scale whatever the pose (poses differ in box width from arms and
    in height from leaning). One object per look, because talk entries find the drawn character by identity."""
    k = (c, pose, e, x, y, h, ref_pose)
    if k not in _fitc:
        def box(p):
            a = img(f'public/kit2/talk_{c}3f{p}_{e}_X.png')[..., 3] > 128
            ys = np.nonzero(a.any(1))[0]; xs = np.nonzero(a.any(0))[0]
            lo = a[int(ys.max() - 0.08 * (ys.max() - ys.min())):ys.max()]; fx = np.nonzero(lo.any(0))[0]
            return ys.max() - ys.min(), (xs.min() + xs.max()) / 2, (fx.min() + fx.max()) / 2
        hr = box(ref_pose)[0]; hp, cx, fx = box(pose)
        H = h * hp / hr; sc = H / hp
        _fitc[k] = Char(c, pose, e, x - (fx - cx) * sc, y, H, **kw)
    return _fitc[k]

def shadow_sprite(w, h):
    k = f'shadow{w}x{h}'
    if k not in _cache:
        W, H = int(w * 1.6), int(h * 3)
        m = np.zeros((H, W), np.float32); cv2.ellipse(m, (W // 2, H // 2), (w // 2, h // 2), 0, 0, 360, 1.0, -1)
        m = cv2.GaussianBlur(m, (0, 0), h * 0.35)
        sp = np.zeros((H, W, 4), np.uint8); sp[..., :3] = (40, 30, 60); sp[..., 3] = (m * 110).astype(np.uint8)
        _cache[k] = sp
    return _cache[k]


def cam_matrix(cx, cy, z):
    k = OW / 944 * z
    return np.array([[k, 0, OW / 2 - k * cx], [0, k, OH / 2 - k * cy]], np.float32)


def compose(M2, N):
    A = np.vstack([M2, [0, 0, 1]]); B = np.vstack([N, [0, 0, 1]])
    return (A @ B)[:2].astype(np.float32)


def draw(out, rgba, M):
    w = cv2.warpAffine(rgba, M, (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    a = w[..., 3:4].astype(np.float32) / 255
    out[:] = (w[..., :3] * a + out * (1 - a)).astype(np.uint8)


def render_shot(shot, t_global, set_img):
    t = t_global - shot['t0']; dur = shot['t1'] - shot['t0']
    if 'card' in shot:                      # full-frame graphic (title / end card), slow 3% push
        im = img(shot['card'])[..., :3]; z = 1 + 0.03 * t / max(dur, 0.1)
        M = np.array([[z, 0, OW / 2 * (1 - z)], [0, z, OH / 2 * (1 - z)]], np.float32)
        return cv2.warpAffine(im, M, (OW, OH), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    if 'set' in shot: set_img = img(shot['set'])
    (cx0, cy0, z0) = shot['cam']; push = shot.get('push', 0.05)
    z = z0 * (1 + push * t / max(dur, 0.1))
    sn = shot.get('snap')                   # (time in shot, zoom factor): 0.12 s snap zoom on the punch word
    if sn and t >= sn[0]:
        z *= 1 + (sn[1] - 1) * ease((t - sn[0]) / 0.12)
    cx, cy = cx0, cy0
    g = shot.get('glide_from')
    if g is not None and t < 0.35:
        u = ease(t / 0.35); cx = g[0] + (cx0 - g[0]) * u; cy = g[1] + (cy0 - g[1]) * u; z = g[2] + (z - g[2]) * u
    C = cam_matrix(cx, cy, z)
    out = cv2.warpAffine(set_img, C, (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)[..., :3].copy()
    walk = shot.get('walk', {})             # {char index: world px, or (px, bob px)}: a smooth walk-off; bob 0 by default
                                            # (user 2026-12-17: the up-and-down step bob "doesn't look good")
    for ci, ch in enumerate(shot['chars']):
        v = 'X'
        for (who, key, at, a, b) in shot.get('talk', []):
            if who is ch:
                tf = t_global - at + a        # time inside the clip
                if a <= tf < b:
                    fi = int(tf * FPS); s = VIS[key]
                    if 0 <= fi < len(s): v = s[fi]
        wx = wy = 0.0
        if ci in walk:
            dx, bob = walk[ci] if isinstance(walk[ci], tuple) else (walk[ci], 0)
            u = t / max(dur, 0.1); u = u * u * (3 - 2 * u) * 0.5 + u * 0.5      # eased start/stop
            wx = dx * u; wy = -abs(np.sin(np.pi * t / 0.32)) * bob
        T = np.array([[1, 0, wx], [0, 1, wy]], np.float32)
        if ch.shadow:
            sp = shadow_sprite(*ch.shadow); H, W = sp.shape[:2]
            draw(out, sp, compose(C, np.array([[1, 0, ch.x + wx - W / 2], [0, 1, ch.y - H / 2]], np.float32)))
        draw(out, img(ch.path(v, ch.blink if ch.blinking(t_global) else None)), compose(C, compose(T, ch.place())))
    ov = shot.get('overlay')                # (rgba path, fade-in start in shot, fade-out start in shot)
    if ov and t >= ov[1]:
        o = img(ov[0]).copy(); u = min(1, (t - ov[1]) / 0.2)
        if len(ov) > 2 and t >= ov[2]: u *= max(0, 1 - (t - ov[2]) / 0.2)
        o[..., 3] = (o[..., 3] * u).astype(np.uint8)
        draw(out, o, np.array([[1, 0, 0], [0, 1, 0]], np.float32))
    dk = shot.get('dark')                   # blackout: dict(level, light=(world x, y) | None, r=world radius)
    if dk:                                  # dim cool room; a torch is a tight warm pool with a small glow at the phone
        lvl = dk.get('level', 0.22); f = out.astype(np.float32)
        res = f * np.array([lvl * 1.15, lvl * 0.98, lvl * 0.82], np.float32)
        if dk.get('light') is not None:
            lx, ly = dk['light']; px = C[0, 0] * lx + C[0, 2]; py = C[1, 1] * ly + C[1, 2]; r = dk.get('r', 170) * C[0, 0]
            yy, xx = np.ogrid[:OH, :OW]
            d2 = ((xx - px) ** 2 + (yy - py) ** 2) / max(r, 1) ** 2
            m = (np.exp(-d2 * 2.2) * dk.get('bright', 0.9))[..., None].astype(np.float32)
            warm = f * np.array([0.88, 0.97, 1.05], np.float32)
            res = res * (1 - m) + warm * m
            g = np.exp(-d2 * 60)[..., None].astype(np.float32) * (120 if dk.get('core', True) else 0)   # the torch itself
            res += g * np.array([0.85, 0.97, 1.0], np.float32)
        out = np.clip(res, 0, 255).astype(np.uint8)
    return out


def run(scene, out_path):
    set_img = img(scene['set']) if scene.get('set') else None
    shots = scene['shots']; T = shots[-1]['t1']; n = int(T * FPS)
    os.makedirs('/tmp/scene_frames', exist_ok=True)
    for f in os.listdir('/tmp/scene_frames'): os.remove('/tmp/scene_frames/' + f)
    for i in range(n):
        t = i / FPS
        k = max(j for j, s in enumerate(shots) if s['t0'] <= t)
        fr = render_shot(shots[k], t, set_img)
        dd = shots[k].get('dis', 0.2)       # dissolve length; a shot may ask for a longer one (key 'dis', seconds)
        if k > 0 and shots[k].get('trans') == 'dissolve' and t - shots[k]['t0'] < dd:
            prev = render_shot(shots[k - 1], t, set_img); u = (t - shots[k]['t0']) / dd
            fr = cv2.addWeighted(prev, 1 - u, fr, u, 0)
        vf = scene.get('vfade', 0)            # fade the picture to black over the last vfade seconds
        if vf and t > T - vf:
            fr = (fr.astype(np.float32) * max(0.0, (T - t) / vf)).astype(np.uint8)
        if scene.get('bug'):                # small show logo on every frame (scene key 'bug': full-frame rgba png)
            draw(fr, img(scene['bug']), np.array([[1, 0, 0], [0, 1, 0]], np.float32))
        cv2.imwrite(f'/tmp/scene_frames/{i:05d}.jpg', fr, [cv2.IMWRITE_JPEG_QUALITY, 95])
    # audio: voices (clip segments) + room tone
    ins, filt, k = [], [], 0
    for entry in scene['audio']:             # (path, at, a, b, vol[, extra ffmpeg filter, e.g. 'highpass=f=250'])
        path, at, a, b, vol = entry[:5]; extra = (entry[5] + ',') if len(entry) > 5 else ''
        ins += ['-i', path]
        trim = f'atrim={a}:{b},asetpts=PTS-STARTPTS,' if b else ''
        filt.append(f'[{k + 1}:a]{trim}{extra}volume={vol},adelay={int(at * 1000)}:all=1,apad[a{k}]'); k += 1
    mix = ''.join(f'[a{j}]' for j in range(k)) + f'amix=inputs={k}:normalize=0:duration=longest,atrim=0:{T},afade=t=out:st={T - scene.get("fade", 0.8)}:d={scene.get("fade", 0.8)}[aout]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', '/tmp/scene_frames/%05d.jpg'] + ins +
                   ['-filter_complex', ';'.join(filt) + ';' + mix, '-map', '0:v', '-map', '[aout]',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-tune', 'animation', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '192k', '-t', str(T), out_path], check=True)
    print('wrote', out_path, n, 'frames')


# ---------------------------------------------------------------- scenes
def test_pudim():
    """Ep. 1 test: Mãe accuses -> Paçoca deadpan. Set: Canva MAHdoNbP6ZI (sofa, vertical)."""
    A = 'public/audio/pacoca/'; P = 'public/audio/plateia/'
    # Paçoca sits ON the left seat cushion: the cushion's top surface runs y 1160 (back) - 1210 (front edge)
    PX, PY, PH = 165, 1203, 380
    pac = Char('pac', 0, 'neutral', PX, PY, PH, shadow=(250, 26))
    pac_un = Char('pac', 0, 'unimpressed', PX, PY, PH, shadow=(250, 26))
    pac_sm = Char('pac', 0, 'smug', PX, PY, PH, shadow=(250, 26))
    # Mãe stands on the floor in front of the sofa (closer to camera, so taller); her fingertip (pose 1) ends just
    # short of his face: tip at about (300, 940) in world px
    MX, MY, MH = 575, 1655, 1180
    mae_ang = Char('mae', 1, 'angry', MX, MY, MH, shadow=(380, 34))
    mae_sus = Char('mae', 2, 'suspicious', MX, MY, MH, shadow=(380, 34))
    hp = pac.head_world(0.78); hm = mae_ang.head_world(0.86)
    WIDE = (472, 1100, 1.0)
    PAC_CU = (hp[0] + 40, hp[1] + 40, 2.3)          # close-up on his face
    PAC_MED = (hp[0] + 120, hp[1] + 170, 1.45)        # medium: him + a bit of sofa
    MAE_CU = (hm[0] - 30, hm[1] + 60, 2.0)
    PAC_CU2 = (hp[0] + 40, hp[1] + 30, 2.6)
    shots = [
        dict(t0=0.0, t1=1.6, cam=WIDE, chars=[pac, mae_ang], talk=[(mae_ang, 'EP1-MAE01', 0.0, 10.95, 12.1)]),
        dict(t0=1.6, t1=2.6, cam=PAC_CU, trans='dissolve', chars=[pac_un, mae_ang]),
        dict(t0=2.6, t1=5.6, cam=PAC_MED, trans='glide', glide_from=PAC_CU, chars=[pac, mae_ang],
             talk=[(pac, 'EP1-PAC01', 2.75, 0.0, 2.7)]),
        dict(t0=5.6, t1=6.9, cam=MAE_CU, trans='dissolve', chars=[pac, mae_sus]),
        dict(t0=6.9, t1=9.3, cam=PAC_MED, trans='dissolve', chars=[pac_sm, mae_sus], push=0.04,
             talk=[(pac_sm, 'EP1-PAC01', 7.0, 3.7, 5.3)]),
        dict(t0=9.3, t1=12.6, cam=PAC_CU2, trans='glide', glide_from=PAC_MED, chars=[pac_un, mae_sus], push=0.03,
             talk=[(pac_un, 'EP1-PAC01', 9.7, 7.05, 8.0)]),
    ]
    audio = [
        (A + 'EP1-MAE01.wav', 0.0, 10.95, 12.1, 1.0),
        (A + 'EP1-PAC01.wav', 2.75, 0.0, 2.7, 1.0),
        (A + 'EP1-PAC01.wav', 7.0, 3.7, 5.3, 1.0),
        (A + 'EP1-PAC01.wav', 9.7, 7.05, 8.0, 1.0),
        # studio audience: reactions land in the gaps right after each joke
        (P + 'ooh.wav', 1.2, 0, None, 0.45),             # after "PAÇOCA!"
        (P + 'laugh_small.wav', 5.5, 0, None, 0.5),      # after "não abro geladeira"
        (P + 'laugh_small.wav', 8.65, 0, None, 0.5),     # after "não como de garfo"
        (P + 'laugh_big.wav', 10.65, 0, None, 0.55),     # after "Foi o Davi." (button)
        ('public/audio/music/music_pacoca.wav', 0, 0, 13, 0.11),     # series music bed (user: 0.22 -> 0.16 -> 0.08 -> up a bit 0.11)
        ('public/audio/amb/amb_living.wav', 0, 0, 13, 0.32),
        ('public/audio/sfx/sfx_fanhum.wav', 0, 0, 8, 0.12),
    ]
    return dict(set='public/kit3/src/set_sofa.png', shots=shots, audio=audio)


SCENES = {'test_pudim': test_pudim}


if __name__ == '__main__':
    name = sys.argv[1]
    if name not in SCENES:                  # episode scenes live in their own module: tools/<name>.py, function scene()
        import importlib; SCENES[name] = importlib.import_module(name).scene
    run(SCENES[name](), sys.argv[2])
