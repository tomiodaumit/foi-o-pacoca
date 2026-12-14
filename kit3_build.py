"""Assemble layered Nugget busts: head (no mouth) + outfit layer + ears on top + mouth ink.
Every frame of an outfit/expression uses the SAME head and body pixels at the SAME place; only the mouth differs.
-> public/kit2/talk_nug3<o>_<expr>_<A..X,0..4,blink>.png   o: b = bandana, x = Christmas sweater, p = plain"""
import json, shutil, numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
K3 = 'public/kit3/'; K2 = 'public/kit2/'
EXPR = ['neutral', 'happy', 'scared', 'suspicious', 'sad', 'determined']
OUT = {'b': 0, 'x': 1, 'p': 2}
VIS = 'ABCDEFGHX'
def load(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
def nose(a, y0f=0.3, y1f=0.85):
    H, W = a.shape[:2]
    d = (a[..., :3].max(2) < 70) & (a[..., 3] > 200)
    d[:int(H*y0f)] = False; d[int(H*y1f):] = False
    lab, k = ndi.label(d); best = None
    for i, sl in enumerate(ndi.find_objects(lab)):
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start; cx = (sl[1].start + sl[1].stop) / 2
        area = (lab[sl] == i + 1).sum()
        if area < 150 or not (0.3 * W < cx < 0.7 * W) or not (0.4 < h / max(w, 1) < 1.3): continue
        cy = (sl[0].start + sl[0].stop) / 2
        if best is None or cy > best[0]: best = (cy, i + 1)
    ys, xs = np.nonzero(lab == best[1])
    return xs.mean(), ys.min(), ys.max(), xs.max() - xs.min()
def over(dst, src, x, y):
    h, w = src.shape[:2]; H, W = dst.shape[:2]
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    s = src[y0-y:y1-y, x0-x:x1-x]; d = dst[y0:y1, x0:x1]
    sa = s[..., 3:4] / 255; da = d[..., 3:4] / 255
    oa = sa + da * (1 - sa)
    d[..., :3] = np.where(oa > 0, (s[..., :3] * sa + d[..., :3] * da * (1 - sa)) / np.maximum(oa, 1e-6), 0)
    d[..., 3:4] = oa * 255
def resize(a, s):
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); return np.asarray(im.resize((max(1, round(im.width*s)), max(1, round(im.height*s))), Image.LANCZOS)).astype(np.float32)
# ---- mouth ink from each cell, positioned relative to the cell's nose ----
mouths = []
for i in range(9):
    c = load(f'{K3}nug_mcell_{i}.png'); H, W = c.shape[:2]
    nx, nt, nb, nw = nose(c, 0.0, 0.6)
    solid = (c[..., 3] > 250)
    cream = np.median(c[solid & (c[..., :3].min(2) > 170)][:, :3], 0)
    dist = np.sqrt(((c[..., :3] - cream) ** 2).sum(2))
    ink = np.clip((dist - 28) / 30, 0, 1) * (c[..., 3] / 255)
    ink[:int(nb) + 3] = 0                                            # drop the nose drawn on the patch
    core = ink > 0.5; lab, k = ndi.label(ndi.binary_dilation(core, iterations=2))
    sz = ndi.sum(core, lab, range(1, k+1)); big = [j+1 for j in range(k) if sz[j] > 120]
    ink *= np.isin(lab, big)                                          # drop freckle dots
    # keep the inside of the mouth opaque (teeth / tongue / cream between lines stays as drawn)
    filled = ndi.binary_fill_holes(ink > 0.5)
    alpha = np.maximum(ink, filled.astype(np.float32) * 0)
    m = c.copy(); m[..., 3] = alpha * 255
    pw = np.nonzero((c[..., 3] > 200).any(0))[0]; mouths.append((m, nx, nb, pw.max() - pw.min()))
made = []
meta = json.load(open('src/kit2.json'))
for o, bi in OUT.items():
    body0 = load(f'{K3}nug_body_{bi}.png')
    for ei, ex in enumerate(EXPR):
        head = load(f'{K3}nug_head_{ei}.png'); hH, hW = head.shape[:2]
        hx, ht, hb, hw = nose(head)
        # chin: last dark outline in the centre column above the neck stub
        cc = head[:, int(hx)-3:int(hx)+4]
        creamc = ((cc[..., :3].min(2) > 175) & (cc[..., 1] > 228) & (cc[..., 3] > 200)).mean(1) > 0.5
        y = int(hb) + 12
        while y < hH - 1 and not creamc[y]: y += 1          # down to the muzzle
        while y < hH - 1 and creamc[y]: y += 1              # through the muzzle to its first colour change
        chin = y + 2
        sc = 0.80 * hW / body0.shape[1]
        body = resize(body0, sc); bH, bW = body.shape[:2]
        btop = int(np.nonzero((body[..., 3] > 128).any(1))[0][0])
        # neck opening = the inside colour under the rim, connected region -> its bottom edge
        seed = body[btop + int(0.06 * bH), bW // 2, :3]
        same = (np.sqrt(((body[..., :3] - seed) ** 2).sum(2)) < 40) & (body[..., 3] > 200)
        lab, k = ndi.label(same); hole = lab == lab[btop + int(0.06 * bH), bW // 2]
        hole_bot = int(np.nonzero(hole.any(1))[0].max())
        # muzzle width of the head at the mouth level (cream span)
        rowy = int(hb + 0.35 * (chin - hb)); rr = head[rowy]
        cream_x = np.nonzero((rr[:, :3].min(1) > 175) & (rr[:, 0] > 230) & (rr[:, 3] > 200))[0]
        muzzle_w = cream_x.max() - cream_x.min() if len(cream_x) else hw * 3
        head = head.copy(); head[chin + 4:, :, 3] = 0              # no neck stub: the chin sits on the collar
        CW, CH = 620, 700
        cv = np.zeros((CH, CW, 4), np.float32)
        bx = (CW - bW) // 2; by = CH - bH
        hxp = int(CW / 2 - hx); hyp = int(by + hole_bot + 0.03 * bH - chin)
        over(cv, body, bx, by)
        over(cv, head, hxp, hyp)
        # ears back on top of the body
        R, G, B, A = [head[..., k] for k in range(4)]
        ear = (R > 70) & (R < 175) & (G > 25) & (G < 110) & (B < 70) & (R - B > 40) & (A > 200)
        lab, k = ndi.label(ear); sz = ndi.sum(ear, lab, range(1, k+1))
        ear = np.isin(lab, [j+1 for j in range(k) if sz[j] > 2500])
        ear = ndi.binary_dilation(ear, iterations=4) & (A > 20) & (np.arange(hH)[:, None] > hb)
        el = head.copy(); el[..., 3] *= ear
        over(cv, el, hxp, hyp)
        nxc, nbc = hxp + hx, hyp + hb
        for L, (m, mx, mb, mw) in zip(VIS, mouths):
            s = 0.98 * muzzle_w / mw; mm = resize(m, s)
            fr = cv.copy(); over(fr, mm, int(round(nxc - mx * s)), int(round(nbc - mb * s)))
            n = f'talk_nug3{o}_{ex}_{L}'
            Image.fromarray(fr.clip(0, 255).astype(np.uint8)).save(K2 + n + '.png'); made.append(n)
        for d, L in zip('01234', 'XCDEB'):
            shutil.copy(f'{K2}talk_nug3{o}_{ex}_{L}.png', f'{K2}talk_nug3{o}_{ex}_{d}.png'); made.append(f'talk_nug3{o}_{ex}_{d}')
        shutil.copy(f'{K2}talk_nug3{o}_{ex}_X.png', f'{K2}talk_nug3{o}_{ex}_blink.png'); made.append(f'talk_nug3{o}_{ex}_blink')
for n in made:
    a = np.asarray(Image.open(K2 + n + '.png'))[..., 3] > 40; ys, xs = np.nonzero(a)
    meta[n] = {'w': a.shape[1], 'h': a.shape[0], 'bx': int(xs.min()), 'by': int(ys.min()), 'bw': int(xs.max()-xs.min()+1), 'bh': int(ys.max()-ys.min()+1)}
json.dump(meta, open('src/kit2.json', 'w'), indent=0)
print(len(made), 'frames')
