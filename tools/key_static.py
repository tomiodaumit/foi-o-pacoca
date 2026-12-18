"""Key a single green-screen drawing (whole figure, no lip sync) into an RGBA frame cropped to the figure.
usage: python3 tools/key_static.py <green png> <out rgba png> [--crumbs]
--crumbs keeps small loose bits too (crumbs, drops), not only the biggest shape."""
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1]); b, g, r = [im[..., i].astype(int) for i in range(3)]
green = (g > 150) & (g - np.maximum(r, b) > 60)
a = np.where(green, 0, 255).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats((a > 0).astype(np.uint8))      # keep the figure only
if '--crumbs' in sys.argv:
    a[np.isin(lab, [0] + [i for i in range(1, n) if st[i, 4] < 6])] = 0
else:
    a[lab != 1 + np.argmax(st[1:, 4])] = 0
a = cv2.GaussianBlur(a if '--crumbs' in sys.argv else cv2.erode(a, np.ones((2, 2), np.uint8)), (3, 3), 0)
im[..., 1] = np.minimum(g, np.maximum(r, b) + 10).astype(np.uint8)   # despill green fringe
out = np.dstack([im, a]); ys, xs = np.nonzero(a > 8)
cv2.imwrite(sys.argv[2], out[ys.min():ys.max() + 1, xs.min():xs.max() + 1])
