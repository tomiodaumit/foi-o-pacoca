"""nº 11: Neide's beach sheet A (Canva MAHeFxnKtnk) has figures that touch, and pose 3 holds a GREEN banknote that
the green key would remove. Split the touching figures (erode until they separate, give each pixel to the nearest
part), recolour the banknote blue, and lay the 4 figures out on a wider green sheet with gaps.
in:  public/kit3/src/neide_beach_a.png   out: public/kit3/src/neide_beach_a_spread.png"""
from PIL import Image
import numpy as np
from scipy import ndimage as ndi

a = np.array(Image.open('public/kit3/src/neide_beach_a.png').convert('RGB')); ai = a.astype(int)
g = (ai[..., 1] > 180) & (ai[..., 1] - np.maximum(ai[..., 0], ai[..., 2]) > 80)
lab, k = ndi.label(~g); sz = ndi.sum(np.ones_like(lab), lab, range(1, k + 1)); big = np.argsort(sz)[::-1][:3] + 1
m1 = lab == big[0]
e = ndi.binary_erosion(m1, iterations=4); l2, _ = ndi.label(e); s2 = ndi.sum(np.ones_like(l2), l2, range(1, l2.max() + 1))
seeds = np.zeros_like(l2)
for n, j in enumerate(np.argsort(s2)[::-1][:2] + 1): seeds[l2 == j] = n + 1
_, (iy, ix) = ndi.distance_transform_edt(seeds == 0, return_indices=True); asg = seeds[iy, ix]
masks = sorted([m1 & (asg == 1), m1 & (asg == 2), lab == big[1], lab == big[2]], key=lambda m: np.nonzero(m.any(0))[0].mean())

# banknote in the last pose: everything inside its black outline, green tones turned blue
box = np.zeros(g.shape, bool); box[460:540, 1570:1670] = True
note = ndi.binary_fill_holes(box & ~g) & box
gn = note & (ai[..., 1] > ai[..., 0] + 20) & (ai[..., 1] > ai[..., 2] + 20)
rc = ai.copy()
rc[gn, 0] = (ai[gn, 0] * 0.6).astype(int); rc[gn, 2] = ai[gn, 1]; rc[gn, 1] = (ai[gn, 1] * 0.65).astype(int)
masks[3] = masks[3] | note

out = np.zeros((944, 4 * 560, 3), np.uint8); out[...] = (0, 255, 0)
for i, m in enumerate(masks):
    xs = np.nonzero(m.any(0))[0]; x0, x1 = xs.min(), xs.max() + 1
    ox = i * 560 + (560 - (x1 - x0)) // 2
    out[:, ox:ox + x1 - x0] = np.where(m[:, x0:x1, None], rc[:, x0:x1], [0, 255, 0])
Image.fromarray(out).save('public/kit3/src/neide_beach_a_spread.png')
