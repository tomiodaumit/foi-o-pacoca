"""nº 11: Paçoca buried in the sand. Splits the keyed sand mound (Canva MAHeF-le6eE) into a BACK layer (the far rim of
the hole + a dark sand fill inside the hole) drawn behind Paçoca, and a FRONT layer (everything else) drawn over him,
so his head comes out of the hole. → talk_moundb3f0_sand_X.png (back), talk_moundf3f0_sand_X.png (front)"""
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
a = np.array(Image.open('public/kit2/talk_mound3f0_sand_X.png').convert('RGBA'))
H, W = a.shape[:2]
hole = ndi.binary_fill_holes(a[..., 3] > 0) & (a[..., 3] == 0)
lab, k = ndi.label(hole); sz = ndi.sum(np.ones_like(lab), lab, range(1, k + 1)); hole = lab == (np.argmax(sz) + 1)
ys, xs = np.nonzero(hole); cy = int(ys.mean()); x0, x1 = xs.min() - 14, xs.max() + 14
print('hole', xs.min(), xs.max(), ys.min(), ys.max(), 'centre', int(xs.mean()), cy, 'size', W, H)
back = np.zeros_like(a); front = a.copy()
sel = np.zeros((H, W), bool); sel[:cy, x0:x1 + 1] = True
back[sel] = a[sel]; front[sel] = 0
back[hole] = (150, 105, 45, 255)                      # dark wet sand inside the hole
Image.fromarray(back).save('public/kit2/talk_moundb3f0_sand_X.png')
Image.fromarray(front).save('public/kit2/talk_moundf3f0_sand_X.png')
