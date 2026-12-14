"""kit3: layered puppet parts cut from green-screen Canva sheets (2026-12-06)."""
import numpy as np, sys
from PIL import Image
from scipy import ndimage as ndi
S = 'public/kit3/src/'; O = 'public/kit3/'
def key(path):
    a = np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    spill = g - np.maximum(r, b)
    alpha = 1 - np.clip((spill - 25) / 70, 0, 1)
    g2 = np.where(spill > 0, np.maximum(r, b) + np.clip(spill, 0, None) * 0.0, g)   # despill: no green tint on edges
    out = np.dstack([r, np.minimum(g, g2), b, alpha * 255])
    return out
def parts(a, n, rows=None, cols=None):
    m = a[..., 3] > 128
    lab, k = ndi.label(m)
    sz = ndi.sum(m, lab, range(1, k + 1))
    keep = np.argsort(sz)[::-1][:n] + 1
    boxes = []
    for i in keep:
        sl = ndi.find_objects((lab == i).astype(int))[0]
        boxes.append((sl, lab == i))
    boxes.sort(key=lambda t: (round(t[0][0].start / (a.shape[0] / (rows or 1))), t[0][1].start))
    out = []
    for sl, mm in boxes:
        y0, y1, x0, x1 = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
        c = a[max(0, y0-4):y1+4, max(0, x0-4):x1+4].copy()
        mk = ndi.binary_dilation(mm, iterations=3)[max(0, y0-4):y1+4, max(0, x0-4):x1+4]
        c[..., 3] *= mk
        out.append(c)
    return out
def save(c, n): Image.fromarray(c.clip(0, 255).astype(np.uint8)).save(O + n + '.png')
if __name__ == '__main__':
    for i, c in enumerate(parts(key(S + 'nug_heads.png'), 6, rows=2)): save(c, f'nug_head_{i}')
    for i, c in enumerate(parts(key(S + 'nug_outfits.png'), 3, rows=1)): save(c, f'nug_body_{i}')
    for i, c in enumerate(parts(key(S + 'nug_mouths.png'), 9, rows=3)): save(c, f'nug_mcell_{i}')
    print('ok')
