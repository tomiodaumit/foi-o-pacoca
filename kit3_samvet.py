"""Layered Sam (close-up busts) and vet (full body), 2026-12-06.
Sam busts: Canva edits of his ORIGINAL expression sheet with mouths removed (T-shirt MAHc-cYJcoI, sweater MAHc-WNMzlk, sparkly party shirt + party hat MAHdLLmMQfw 2026-12-09, pajamas + bedhead MAHdVTe_cyM 2026-12-10).
Vet: mouthless bodies MAHc90gtKwQ (0 neutral). Mouths: Sam MAHc96hzXgw, vet MAHc90EhAEM (3x3: A B C / D E F / G H X).
Each new drawing is aligned onto the OLD sprite's canvas (eyes/glasses match), so rig placement stays identical.
Mouths go where the old mouths were, scaled to the old mouth width.
-> talk_sam3_<expr>_<V>, talk_sam3x_<expr>_<V>, cast3_talk_<V> (+ 0/1/2 aliases)"""
import json, shutil, numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
from kit3_cut import key
K2, K3 = 'public/kit2/', 'public/kit3/'
VIS = 'ABCDEFGHX'
def load(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
def gray(a):
    al = a[..., 3:4] / 255; return (a[..., :3].mean(2, keepdims=True) * al + 255 * (1 - al))[..., 0].astype(np.uint8)
def save(a, n): Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(K2 + n + '.png')
def row_split(m):
    """party sheet (2026-12-09): bottom-row hat pom-poms touch the top-row shirts. Split the rows at y 470,
    giving each pom-pom disc (centre found below the cut) to the bottom row."""
    H, W = m.shape; cut = 470; yy, xx = np.mgrid[:H, :W]; disc = np.zeros_like(m)
    lab1, k1 = ndi.label(m[cut:cut + 40])
    for j in range(1, k1 + 1):
        ys, xs = np.nonzero(lab1 == j)
        if np.ptp(xs) < 60:                                   # a pom-pom stem/ball, not a shirt
            cx, r = xs.mean(), np.ptp(xs) / 2 + 5; cy = cut + 8
            disc |= (xx - cx) ** 2 + (yy - cy) ** 2 <= (r + 6) ** 2
    top = m & (yy < cut) & ~disc; bot = m & ((yy >= cut) | disc)
    l1, n1 = ndi.label(top); l2, n2 = ndi.label(bot); l2[l2 > 0] += n1
    return l1 + l2, n1 + n2
def pieces(path, n):
    full = key(path); m = full[..., 3] > 60
    lab, k = row_split(m) if 'party' in path else ndi.label(m); sz = ndi.sum(m, lab, range(1, k + 1))
    big = [j + 1 for j in np.argsort(sz)[::-1][:n]]; out = []
    for j in big:
        sl = ndi.find_objects((lab == j).astype(int))[0]; out.append((sl, j))
    out.sort(key=lambda t: (round(t[0][0].start / (full.shape[0] / 3)), t[0][1].start))
    res = []
    for sl, j in out:
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        c = full[max(0, y0 - 3):y1 + 3, max(0, x0 - 3):x1 + 3].copy()
        c[..., 3] *= ndi.binary_dilation(lab == j, iterations=2)[max(0, y0 - 3):y1 + 3, max(0, x0 - 3):x1 + 3]; res.append(c)
    return res
def align(new, old, box, pad=0):
    """scale+shift new onto old's canvas by matching old[box] (eyes) inside new"""
    x0, y0, x1, y1 = box; tpl = gray(old)[y0:y1, x0:x1]; g = gray(new); best = None
    for s in np.arange(0.5, 2.2, 0.01):
        t = cv2.resize(tpl, None, fx=s, fy=s)
        if t.shape[0] >= g.shape[0] or t.shape[1] >= g.shape[1]: continue
        r = cv2.matchTemplate(g, t, cv2.TM_CCOEFF_NORMED); _, mv, _, ml = cv2.minMaxLoc(r)
        if best is None or mv > best[0]: best = (mv, s, ml)
    mv, s, (mx, my) = best
    H, W = old.shape[:2]
    Mx = np.float32([[1 / s, 0, x0 - mx / s], [0, 1 / s, y0 - my / s + pad]])
    out = cv2.warpAffine(new, Mx, (W, H + pad), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    return out, mv
def mouth_ink(c):
    solid = c[..., 3] > 250
    skin = np.median(c[solid][:, :3], 0)
    dist = np.sqrt(((c[..., :3] - skin) ** 2).sum(2))
    ink = np.clip((dist - 30) / 30, 0, 1) * (c[..., 3] / 255)
    core = ink > 0.5; lab, k = ndi.label(core); sz = ndi.sum(core, lab, range(1, k + 1))
    ink *= np.isin(lab, [j + 1 for j in range(k) if sz[j] > 80])
    keep = ink > 0.5
    if keep.any():
        lab2, k2 = ndi.label(ndi.binary_dilation(keep, iterations=4)); sz2 = ndi.sum(keep, lab2, range(1, k2 + 1))
        ink *= (lab2 == (np.argmax(sz2) + 1))   # main mouth only; drops stray cheek marks
    inner = ndi.binary_erosion(ndi.binary_fill_holes(ndi.binary_closing(ink > 0.5, iterations=2)), iterations=1) & solid
    m = c.copy(); m[..., 3] = np.maximum(ink, inner.astype(np.float32)) * 255
    ys, xs = np.nonzero(solid); cy, cx = (ys.min() + ys.max()) / 2, (xs.min() + xs.max()) / 2   # patch centre
    return m, cx, cy
def mouth_box(prefix):
    X = load(K2 + prefix + 'X.png'); D = load(K2 + prefix + 'D.png')
    d = np.abs(X - D).sum(2) > 30; ys, xs = np.nonzero(d)
    return (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2, xs.max() - xs.min()
def over(dst, src, x, y):
    h, w = src.shape[:2]; H, W = dst.shape[:2]
    xa, ya = max(0, x), max(0, y); xb, yb = min(W, x + w), min(H, y + h)
    s = src[ya - y:yb - y, xa - x:xb - x]; d = dst[ya:yb, xa:xb]
    sa = s[..., 3:4] / 255; da = d[..., 3:4] / 255; oa = sa + da * (1 - sa)
    d[..., :3] = np.where(oa > 0, (s[..., :3] * sa + d[..., :3] * da * (1 - sa)) / np.maximum(oa, 1e-6), 0); d[..., 3:4] = oa * 255
def build(bodies_aligned, mouths, mprefix, out_prefix, made, remap=None, pad=0):
    cx, cy, mw = mouth_box(mprefix); cy += pad
    dcell = mouths[3][0]; dw = np.ptp(np.nonzero(dcell[..., 3] > 128)[1])
    s = mw / dw
    byL = dict(zip(VIS, mouths))
    for L in VIS:
        src, k = (remap or {}).get(L, (L, 1.0))
        m, mcx, mcy = byL[src]
        mm = cv2.resize(m, None, fx=s * k, fy=s * k, interpolation=cv2.INTER_AREA)
        fr = bodies_aligned.copy(); over(fr, mm, int(round(cx - mcx * s * k)), int(round(cy - mcy * s * k)))
        save(fr, out_prefix + L); made.append(out_prefix + L)
    for d, L in zip('012', 'XCD'):
        shutil.copy(K2 + out_prefix + L + '.png', K2 + out_prefix + d + '.png'); made.append(out_prefix + d)
made = []
# Sam without lips (user 2026-12-07): F 'oo' -> small round open, G 'f/v' -> narrow teeth, H 'l' -> open mouth
SAM_NOLIPS = {'F': ('E', 0.7), 'G': ('B', 0.8), 'H': ('C', 0.9)}
# ---- Sam ----
PARTY_PAD = 120
S_EXPR = {'neutral': 0, 'happy': 3, 'guilty': 4, 'worried': 5, 'proud': 6}
smouths = [mouth_ink(c) for c in pieces(K3 + 'src/sam_mouths.png', 9)]
for sheet, pre, oldpre in [('sam_busts', 'talk_sam3_', 'talk_sam_'), ('sam_busts_x', 'talk_sam3x_', 'talk_samx_'), ('sam_busts_party', 'talk_sam3p_', 'talk_samx_'), ('sam_busts_pj', 'talk_sam3j_', 'talk_sam_')]:
    busts = pieces(K3 + f'src/{sheet}.png', 8)
    for ex, i in S_EXPR.items():
        old = load(K2 + f'{oldpre}{ex}_X.png'); H, W = old.shape[:2]
        pad = PARTY_PAD if 'party' in sheet else 0         # headroom for the party hat (Rig2 SamBust scales h by (H+pad)/H)
        a, score = align(busts[i], old, (int(W * .2), int(H * .3), int(W * .8), int(H * .55)), pad)
        a[..., 3] = np.where(a[..., 3] < 10, 0, a[..., 3])
        print(pre, ex, 'eye match', round(score, 2), a.shape[:2])
        build(a, smouths, f'{oldpre}{ex}_', f'{pre}{ex}_', made, SAM_NOLIPS, pad)
# ---- vet ----
vmouths = [mouth_ink(c) for c in pieces(K3 + 'src/vet_mouths.png', 9)]
vb = pieces(K3 + 'src/vet_bodies.png', 3)
old = load(K2 + 'cast0_talk_X.png')
a, score = align(vb[0], old, (45, 180, 300, 272)); a[..., 3] = np.where(a[..., 3] < 10, 0, a[..., 3])
print('vet glasses match', round(score, 2))
build(a, vmouths, 'cast0_talk_', 'cast3_talk_', made)
meta = json.load(open('src/kit2.json'))
for n in made:
    al = np.asarray(Image.open(K2 + n + '.png'))[..., 3] > 40; ys, xs = np.nonzero(al)
    meta[n] = {'w': al.shape[1], 'h': al.shape[0], 'bx': int(xs.min()), 'by': int(ys.min()), 'bw': int(xs.max() - xs.min() + 1), 'bh': int(ys.max() - ys.min() + 1)}
json.dump(meta, open('src/kit2.json', 'w'), indent=0); print(len(set(made)), 'frames')
