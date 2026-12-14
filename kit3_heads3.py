"""kit3_heads3 (2026-12-07): six NEW expressions from Canva MAHdGBawE5k (green sheet: design DAHdGosPJ8c = image on #00FF00, 2x3):
6 angry 7 shocked 8 smug 9 embarrassed 10 unimpressed 11 excited. Same processing as kit3_heads2 below.
Master heads from the Canva EDIT of the original expression sheet (MAHc9_d7A0k): original faces, no mouth,
proper outlined chin + neck stub. Cut from green, normalised to the neutral's nose size, anchors -> meta.json"""
import json, numpy as np
from PIL import Image
import importlib.util
from kit3_cut import key, parts
spec = importlib.util.spec_from_file_location('kv', 'kit2_visemes_lib.py'); kv = importlib.util.module_from_spec(spec); spec.loader.exec_module(kv)
K2 = 'public/kit2/'; K3 = 'public/kit3/'
NOSE_T = kv.gray(kv.load(K2 + 'nug_mouth_0.png'))[222:274, 236:306]
M = json.load(open(K3 + 'meta.json'))
from scipy import ndimage as ndi
def key_white(path):
    a = np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    mn = a.min(2); white = mn > 228
    lab, n = ndi.label(white)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(border))
    fg = ~bg
    edge = fg & ndi.binary_dilation(bg, iterations=2)
    alpha = np.where(fg, 255.0, 0.0)
    alpha[edge] = np.clip((255 - mn[edge]) / 60.0, 0, 1) * 255
    return np.dstack([a, alpha])
full = key(K3 + 'src/nug_heads_new.png')   # green sheet (Canva design DAHdGosPJ8c), same key + despill as the originals
m = full[..., 3] > 60; lab, n = ndi.label(m); sz = ndi.sum(m, lab, range(1, n + 1))
big = [j + 1 for j in np.argsort(sz)[::-1][:6]]
print('separate shapes (6 biggest, px):', sorted([int(sz[j - 1]) for j in big]), ' 7th biggest:', int(sorted(sz)[-7]) if n > 6 else 0)
boxes = []
for j in big:
    sl = ndi.find_objects((lab == j).astype(int))[0]; boxes.append((sl, j))
boxes.sort(key=lambda t: (t[0][0].start > full.shape[0] / 2, t[0][1].start))
heads = []
for sl, j in boxes:
    y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
    c = full[max(0, y0 - 4):y1 + 4, max(0, x0 - 4):x1 + 4].copy()
    mk = ndi.binary_dilation(lab == j, iterations=3)[max(0, y0 - 4):y1 + 4, max(0, x0 - 4):x1 + 4]
    c[..., 3] *= mk; heads.append(c)
    print('head box', (x0, y0, x1, y1), 'touches sheet edge:', x0 < 3 or y0 < 3 or x1 > full.shape[1] - 3 or y1 > full.shape[0] - 3)
for i in range(6, 12):      # 6 angry 7 shocked 8 smug 9 embarrassed 10 unimpressed 11 excited
    a = heads[i - 6]; H, W = a.shape[:2]
    _, sc, c = kv.find(a, NOSE_T, 0.6, 1.5, int(H * 0.8))
    hx, hb, hw = float(c[0]), float(c[1] + 26 * sc), 70 * sc
    col = a[:, int(hx) - 2:int(hx) + 3]
    dark = (col[..., :3].max(2) < 90).mean(1) > 0.5
    cream = ((col[..., :3].min(2) > 170) & (col[..., 1] > 215)).mean(1) > 0.5
    y = int(hb) + 8
    while y < H - 1 and not cream[y]: y += 1      # into the muzzle
    while y < H - 1 and not dark[y]: y += 1       # down to the chin outline
    while y < H - 1 and dark[y]: y += 1           # through it
    chin = y
    # remove the head's own neck stub as a shape: flood its inside from the bottom centre over non-dark pixels,
    # then widen sideways/down to take its outline (the chin outline above stays)
    dk = (a[..., :3].max(2) < 110) | (a[..., 3] < 60)
    seed_y = H - 1
    while seed_y > chin and (dk[seed_y, int(hx)] or a[seed_y, int(hx), 3] < 200): seed_y -= 1
    lab, n = ndi.label(~dk); stub = lab == lab[seed_y, int(hx)]
    stub &= (np.arange(H)[:, None] > chin - 25)
    grow = stub.copy()
    for k in range(1, 7):
        grow |= np.roll(stub, k, 1) | np.roll(stub, -k, 1) | np.roll(stub, k, 0)
    grow &= (np.arange(H)[:, None] > chin - 25)
    keep_outline = np.zeros_like(grow)
    a[..., 3] *= ~grow
    # new sheet: the stub's flood can miss (outlined stub), so also clear the centre below the chin outline (ears untouched)
    a[chin + 2:, max(0, int(hx - 0.2 * W)):int(hx + 0.2 * W), 3] = 0
    sol = a[..., 3] > 60; lb, nn = ndi.label(sol); szs = ndi.sum(sol, lb, range(1, nn + 1))
    a[..., 3] *= ndi.binary_dilation(lb == (np.argmax(szs) + 1), iterations=2)
    # match the originals' line darkness (old lines average ~21, these ~30): darken only the line pixels
    v = a[..., :3].max(2); k = np.clip(v / 120.0, 0, 1); fac = np.where(v < 120, 0.68 + 0.32 * k, 1.0)
    a[..., :3] *= fac[..., None]
    f = 70.0 / hw
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); im = im.resize((round(W * f), round(H * f)), Image.LANCZOS)
    im.save(f'{K3}nug_head_{i}.png')
    M[f'head_{i}'] = {'nx': hx * f, 'nb': hb * f, 'band': chin * f, 'f': f}
    print(i, 'nose match', round(_, 2), 'chin', chin, 'of', H)
json.dump(M, open(K3 + 'meta.json', 'w'), indent=1)
