"""Master heads from Nugget's ORIGINAL art (2026-12-06): cut at the chin (drops bandana) + erase the drawn mouth once.
Outfit chests: bandana from the original neutral bust, sweater from the approved sweater sheet (nug_exprx_0).
-> public/kit3/nug_head_<i>.png (overwrites the Canva heads) and nug_body_0 (bandana) / nug_body_1 (sweater)"""
import numpy as np, cv2
from PIL import Image
from scipy import ndimage as ndi
K2 = 'public/kit2/'; K3 = 'public/kit3/'
BASES = ['nug_mouth_0', 'nug_expr_1', 'nug_expr_2', 'nug_expr_3', 'nug_expr_4', 'nug_expr_5']  # neutral happy scared suspicious sad determined
def load(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
def save(a, p): Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(p)
def nose(a):
    H, W = a.shape[:2]
    d = (a[..., :3].max(2) < 70) & (a[..., 3] > 200); d[:int(H*.3)] = False; d[int(H*.75):] = False
    lab, k = ndi.label(d); best = None
    for i, sl in enumerate(ndi.find_objects(lab)):
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start; cx = (sl[1].start + sl[1].stop) / 2
        if (lab[sl] == i+1).sum() < 150 or not (0.3*W < cx < 0.7*W) or not (0.4 < h/max(w, 1) < 1.3): continue
        cy = (sl[0].start + sl[0].stop) / 2
        if best is None or cy > best[0]: best = (cy, i+1)
    ys, xs = np.nonzero(lab == best[1]); return xs.mean(), ys.min(), ys.max(), xs.max() - xs.min()
def chin_of(a, hx, hb):
    H, W = a.shape[:2]
    x0, x1 = int(hx - 0.18 * W), int(hx + 0.18 * W)
    band = a[:, x0:x1]
    red = (band[..., 0] > 150) & (band[..., 1] < 90) & (band[..., 3] > 200)
    frac = red.mean(1); frac[:int(hb) + 10] = 0
    rows = np.nonzero(frac > 0.35)[0]
    return int(rows[0]) if len(rows) else H - 1
import importlib.util
spec = importlib.util.spec_from_file_location('kv', 'kit2_visemes_lib.py'); kv = importlib.util.module_from_spec(spec); spec.loader.exec_module(kv)
NOSE_T = kv.gray(kv.load(K2 + 'nug_mouth_0.png'))[222:274, 236:306]
def nose_t(a):
    _, sc, c = kv.find(a, NOSE_T, 0.7, 1.4, 340)
    return float(c[0]), float(c[1] - 26 * sc), float(c[1] + 26 * sc), 70 * sc
import json
META = {}
def rescale(a, f):
    im = Image.fromarray(a.clip(0,255).astype(np.uint8)); return np.asarray(im.resize((round(im.width*f), round(im.height*f)), Image.LANCZOS)).astype(np.float32)
for i, bn in enumerate(BASES):
    a = load(K2 + bn + '.png'); H, W = a.shape[:2]
    if bn == 'nug_expr_2':   # the original surprised drawing has a stray outline sliver right of the ear
        a[205:285, 439:, 3] = 0
        box = a[205:285, 420:445]; box[..., 3] = np.where(box[..., :3].min(2) > 140, 0, box[..., 3])
    hx, ht, hb, hw = nose_t(a)
    band = chin_of(a, hx, hb)
    R, G, B, A = [a[..., k] for k in range(4)]
    yy, xx = np.mgrid[0:H, 0:W]
    cream = (R > 225) & (G > 205) & (B > 150) & (B < 232) & (A > 200)
    # muzzle extent: cream span a little under the nose
    rowy = int(hb + 0.25 * (band - hb)); cs = np.nonzero(cream[rowy])[0]
    cs = cs[np.abs(cs - hx) < W * 0.3]
    mx0, mx1 = (cs.min(), cs.max()) if len(cs) else (hx - hw * 1.4, hx + hw * 1.4)
    mcx, rx = (mx0 + mx1) / 2, (mx1 - mx0) / 2 * 0.93
    cy = (hb + band) / 2 + 4; ry = (band - hb) / 2 + 8
    ell = ((xx - mcx) / rx) ** 2 + ((yy - cy) / ry) ** 2 < 1
    ell2 = ((xx - mcx) / (rx * 1.12)) ** 2 + ((yy - cy) / (ry * 1.25)) ** 2 < 1
    dark = a[..., :3].max(2) < 140
    nosebox = (np.abs(xx - hx) < hw * 0.62) & (yy < hb)
    white = (a[..., :3].min(2) > 232) & (yy >= hb - 1) & (yy < hb + 0.5 * (band - hb)) & ell2
    mk = ((((ell & ~cream) | (ell2 & dark)) & (yy > hb + 3)) | (ell2 & dark & (yy > ht) & ~nosebox)) & (yy < band + 2) & (A > 100)
    mk |= white
    mk = ndi.binary_dilation(mk, iterations=3) & ell2
    cr = np.median(a[cream & ell & ~mk][:, :3], 0)
    fill = a[..., :3].copy(); fill[mk] = cr
    soft = ndi.gaussian_filter(mk.astype(np.float32), 1.5)[..., None]
    a[..., :3] = a[..., :3] * (1 - soft) + fill * soft
    a[..., :3][mk] = cr
    # 2) cut at the chin, keep the ears; then drop every bandana pixel and stray specks
    ear = (R > 70) & (R < 175) & (G > 25) & (G < 115) & (B < 75) & (R - B > 40) & (A > 150)
    lab, k = ndi.label(ear); sz = ndi.sum(ear, lab, range(1, k+1))
    ear = np.isin(lab, [j+1 for j in range(k) if sz[j] > 2500])
    ear = ndi.binary_dilation(ear, iterations=4) & (A > 20)
    keep = (yy < band + 8) | ear
    red = (a[..., 0] > 140) & (a[..., 1] < 110) & (a[..., 2] < 110) & (yy > hb + 20)
    keep &= ~(ndi.binary_dilation(red, iterations=3) & (yy >= band - 2))
    a[..., 3] *= keep
    sol = a[..., 3] > 60; lab, k = ndi.label(sol); sz = ndi.sum(sol, lab, range(1, k+1))
    a[..., 3] *= ndi.binary_dilation(lab == (np.argmax(sz) + 1), iterations=2)
    f = 70.0 / hw
    a = rescale(a, f)
    META[f'head_{i}'] = {'nx': hx * f, 'nb': hb * f, 'band': band * f, 'f': f}
    save(a, f'{K3}nug_head_{i}.png')
    if i == 0:   # bandana chest from the original neutral: everything from just above the bandana down, minus the ears
        body = load(K2 + bn + '.png'); body[..., 3] *= (yy >= band - 2) & ~ear
        ys = np.nonzero((body[..., 3] > 30).any(1))[0]; xs = np.nonzero((body[..., 3] > 30).any(0))[0]
        bb = body[ys.min():ys.max()+1, xs.min():xs.max()+1]; f = 70.0 / hw
        save(rescale(bb, f), f'{K3}nug_body_0.png')
        META['body_0'] = {'nx': (hx - xs.min()) * f, 'top': (band - ys.min()) * f}
    print(bn, 'nose', int(hx), int(hb), 'bandana top', band, 'erased px', int(mk.sum()))
# sweater chest from the approved sweater sheet (neutral), with an edge clean-up (no white rim)
s = load(K2 + 'nug_exprx_0.png'); H, W = s.shape[:2]
hx, ht, hb, hw = nose_t(s)
cc = s[:, int(hx)-20:int(hx)+20]
knit = ((cc[..., 0] > 140) & (cc[..., 1] < 70) & (cc[..., 3] > 200)).mean(1) > 0.5
ktop = int(np.nonzero(knit & (np.arange(H) > hb))[0].min())
R, G, B, A = [s[..., k] for k in range(4)]
ear = (R > 70) & (R < 175) & (G > 25) & (G < 115) & (B < 75) & (R - B > 40) & (A > 150)
lab, k = ndi.label(ear); sz = ndi.sum(ear, lab, range(1, k+1)); ear = ndi.binary_dilation(np.isin(lab, [j+1 for j in range(k) if sz[j] > 1500]), iterations=4)
yy = np.mgrid[0:H, 0:W][0]
s[..., 3] *= (yy >= ktop - 4) & ~ear
# defringe: edge pixels that are near-white get removed, the rest of the edge is darkened to the outline colour
edge = (s[..., 3] > 0) & (ndi.binary_erosion(s[..., 3] > 128, iterations=2) == 0)
whiteish = s[..., :3].min(2) > 170
s[..., 3] = np.where(edge & whiteish, 0, s[..., 3])
ys = np.nonzero((s[..., 3] > 30).any(1))[0]; xs = np.nonzero((s[..., 3] > 30).any(0))[0]
f = 70.0 / hw
save(rescale(s[ys.min():ys.max()+1, xs.min():xs.max()+1], f), f'{K3}nug_body_1.png')
META['body_1'] = {'nx': (hx - xs.min()) * f, 'top': (ktop - ys.min()) * f}
json.dump(META, open(K3 + 'meta.json', 'w'), indent=1)
print('sweater collar top', ktop)
