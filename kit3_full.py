"""Full-body layered Nugget: headless Canva bodies (MAHc-EJZfx8) + the same mouthless heads + mouths.
-> public/kit2/talk_nug3f<p>_<expr>_<V>.png   p: sb sit+bandana, sx sit+sweater, bx box+sweater"""
import json, shutil, numpy as np
from PIL import Image
from scipy import ndimage as ndi
import importlib.util
spec = importlib.util.spec_from_file_location('b2', 'kit3_build2.py')
src = open('kit3_build2.py').read(); pre = src[:src.index("meta = json.load(open('src/kit2.json'))")]
g = {}; exec(pre, g)
load, resize, over, mouths, M3, EXPR, VIS, K3, K2 = (g[k] for k in ['load', 'resize', 'over', 'mouths', 'M3', 'EXPR', 'VIS', 'K3', 'K2'])
from kit3_cut import key
full = key(K3 + 'src/nug_bodies.png'); m = full[..., 3] > 60
lab, n = ndi.label(m); sz = ndi.sum(m, lab, range(1, n + 1)); big = [j + 1 for j in np.argsort(sz)[::-1][:3]]
boxes = sorted([(ndi.find_objects((lab == j).astype(int))[0], j) for j in big], key=lambda t: t[0][1].start)
bodies = []
for sl, j in boxes:
    y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
    c = full[y0:y1, x0:x1].copy(); c[..., 3] *= ndi.binary_dilation((lab == j)[y0:y1, x0:x1], iterations=2); bodies.append(c)
def opening(b):
    """the cream ellipse inside the collar: (cx, top, bottom, width) and the mask"""
    H, W = b.shape[:2]
    top = np.nonzero((b[..., 3] > 128).any(1))[0][0]
    cx = int(np.nonzero(b[top + 3, :, 3] > 128)[0].mean())
    cream = (b[..., 0] > 200) & (b[..., 1] > 170) & (b[..., 2] > 110) & (b[..., 3] > 200)
    lab, k = ndi.label(cream); seed = None
    for y in range(top, top + 80):
        if cream[y, cx]: seed = lab[y, cx]; break
    mk = lab == seed; ys, xs = np.nonzero(mk)
    return cx, ys.min(), ys.max(), xs.max() - xs.min(), mk
import os
CORR = json.load(open('public/kit3/corr.json')) if os.path.exists('public/kit3/corr.json') else {}
meta = json.load(open('src/kit2.json')); made = []
# head width relative to the collar opening, taken from the approved close-up composite (sweater)
for p, bi in [('sb', 0), ('sx', 1), ('bx', 2)]:
    body = bodies[bi].copy(); ocx, otop, obot, ow, omk = opening(body)
    if p == 'sb':
        body[omk, 0] = 170; body[omk, 1] = 100; body[omk, 2] = 40        # bandana: opening interior = shaded neck
    else:   # sweater: the inside of the turtleneck reads as darker knit, not fur
        R, G, B = body[..., 0], body[..., 1], body[..., 2]
        inside = ndi.binary_dilation(omk, iterations=10) & ~((R > 140) & (G < 90)) & (np.maximum(np.maximum(R, G), B) > 90) & (body[..., 3] > 100)
        body[inside, 0] = 150; body[inside, 1] = 12; body[inside, 2] = 22
    for ei, ex in enumerate(EXPR):
        head = load(f'{K3}nug_head_{ei}.png'); hm = M3[f'head_{ei}']; hH, hW = head.shape[:2]
        band = int(hm['band'])
        # match his original art: head (top of tuft to collar/bandana rim) = TARGET share of the figure height
        TARGET = {'sb': 0.552, 'sx': 0.549, 'bx': 0.471}[p]
        col0 = int(hm['nx']); hb0 = int(np.nonzero(head[:, col0 - 3:col0 + 4, 3].min(1) > 200)[0].max())
        htop0 = int(np.nonzero((head[..., 3] > 60).any(1))[0][0])
        rim_from_bottom = body.shape[0] - otop            # rim top to the bottom of the figure
        chin_below_rim = (obot + 4) - otop                 # how far the chin hangs below the rim top
        lo, hi = 0.2, 3.0
        for _ in range(40):
            hs = (lo + hi) / 2
            headpart = (hb0 - htop0) * hs - chin_below_rim
            share = headpart / (headpart + rim_from_bottom)
            lo, hi = (hs, hi) if share < TARGET else (lo, hs)
        hs *= CORR.get(p, 1.0)
        h2 = resize(head, hs); H2, W2 = h2.shape[:2]
        nx, nb, bandh = hm['nx'] * hs, hm['nb'] * hs, band * hs
        PAD = int(H2 * 1.0)
        bH, bW = body.shape[:2]
        CW, CH = max(bW, W2) + 40, bH + PAD
        cv = np.zeros((CH, CW, 4), np.float32)
        bx = (CW - bW) // 2; by = PAD
        over(cv, body, bx, by)
        hx = int(bx + ocx - nx)
        col = int(nx); hb = int(np.nonzero(h2[:, col - 3:col + 4, 3].min(1) > 200)[0].max())
        hy = int(by + obot + 4 - hb)                                       # chin bottom just inside the front rim
        over(cv, h2, hx, hy)
        rowy = int(nb + 0.3 * (bandh - nb)); rr = h2[rowy]
        cxs = np.nonzero((rr[:, 0] > 225) & (rr[:, 1] > 205) & (rr[:, 2] > 150) & (rr[:, 3] > 200))[0]
        cxs = cxs[np.abs(cxs - nx) < W2 * 0.3]; muzzle_w = cxs.max() - cxs.min()
        ncx, nby = hx + nx, hy + nb
        for L, (mm0, mx, mb, mw) in zip(VIS, mouths):
            pw = np.nonzero((load(f'{K3}nug_mcell_{VIS.index(L)}.png')[..., 3] > 200).any(0))[0]
            s = 0.95 * muzzle_w / (pw.max() - pw.min()); mm = resize(mm0, s)
            fr = cv.copy(); over(fr, mm, int(round(ncx - mx * s)), int(round(nby - mb * s)))
            ys, xs = np.nonzero(fr[..., 3] > 20); fr = fr[ys.min():ys.max() + 1, xs.min():xs.max() + 1] if L == 'X' else fr
            if L == 'X': crop = (ys.min(), ys.max() + 1, xs.min(), xs.max() + 1)
            nm = f'talk_nug3f{p}_{ex}_{L}'; Image.fromarray(fr.clip(0, 255).astype(np.uint8)).save(K2 + nm + '.png'); made.append(nm)
        # same crop for every frame (X first in VIS? no: X is last) -> recrop all with X's box
        for L in VIS:
            nm = f'talk_nug3f{p}_{ex}_{L}'; a = np.asarray(Image.open(K2 + nm + '.png'))
            if a.shape[0] == CH: Image.fromarray(a[crop[0]:crop[1], crop[2]:crop[3]]).save(K2 + nm + '.png')
        for d, L in zip('01234', 'XCDEB'):
            shutil.copy(f'{K2}talk_nug3f{p}_{ex}_{L}.png', f'{K2}talk_nug3f{p}_{ex}_{d}.png'); made.append(f'talk_nug3f{p}_{ex}_{d}')
        shutil.copy(f'{K2}talk_nug3f{p}_{ex}_X.png', f'{K2}talk_nug3f{p}_{ex}_blink.png'); made.append(f'talk_nug3f{p}_{ex}_blink')
for nm in made:
    a = np.asarray(Image.open(K2 + nm + '.png'))[..., 3] > 40; ys, xs = np.nonzero(a)
    meta[nm] = {'w': a.shape[1], 'h': a.shape[0], 'bx': int(xs.min()), 'by': int(ys.min()), 'bw': int(xs.max() - xs.min() + 1), 'bh': int(ys.max() - ys.min() + 1)}
json.dump(meta, open('src/kit2.json', 'w'), indent=0); print(len(set(made)), 'frames')
