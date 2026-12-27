"""Canva sometimes draws TWO pupils in one eye (one at each side of the white). This keeps one pupil per eye.
usage: python3 tools/fix_double_pupils.py <sheet.png> <out.png> <keep> [--rows=y0,y1] [--dry]
  keep = left | right   which pupil to keep in every eye that has two (the other is painted with the eye's white)
  --rows: only look for eyes between these sheet rows (the heads)
Finds each eye as a white sclera blob, takes the region inside its outline (sclera + dark blobs it touches, holes filled,
eroded so the outline stays), lists the dark blobs inside, and when there are two big ones removes the unwanted one.
Writes /tmp/pupils_dbg.png with every eye boxed (green = kept, red = removed)."""
import sys
import cv2
import numpy as np

args = [a for a in sys.argv[1:] if not a.startswith('--')]
opt = dict((a[2:].split('=') + [''])[:2] for a in sys.argv[1:] if a.startswith('--'))
src, out, keep = args[0], args[1], args[2]
img = cv2.imread(src); H, W = img.shape[:2]
y0, y1 = map(int, opt.get('rows', f'0,{H}').split(','))
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
V, S = hsv[:, :, 2].astype(int), hsv[:, :, 1].astype(int)
white = (V > 215) & (S < 35)
dark = V < 95
band = np.zeros((H, W), bool); band[y0:y1] = True
white &= band
n, lab, st, cen = cv2.connectedComponentsWithStats(white.astype(np.uint8))
dbg = img.copy(); fixed = 0
for i in range(1, n):
    x, y, w, h, ar = st[i]
    if ar < 250 or w > 160 or h > 140 or w < 18 or h < 12:
        continue
    pad = 26
    X0, Y0, X1, Y1 = max(0, x - pad), max(0, y - pad), min(W, x + w + pad), min(H, y + h + pad)
    scl = lab[Y0:Y1, X0:X1] == i
    dk = dark[Y0:Y1, X0:X1]
    # dark blobs that touch the sclera = pupils + outline; the eye = their union with the sclera, holes filled
    nd, ld, sd, _ = cv2.connectedComponentsWithStats(dk.astype(np.uint8))
    touch = cv2.dilate(scl.astype(np.uint8), np.ones((3, 3))) > 0
    eye = scl.copy()
    for j in range(1, nd):
        if (touch & (ld == j)).any() and sd[j, 4] < 6 * ar:
            eye |= ld == j
    ff = eye.astype(np.uint8).copy(); m = np.zeros((ff.shape[0] + 2, ff.shape[1] + 2), np.uint8)
    cv2.floodFill(ff, m, (0, 0), 1)
    filled = eye | (ff == 0)
    # inside the outline: the filled eye eroded; the convex hull of the sclera bounds it so brows/lashes are excluded
    hull = np.zeros_like(ff); cnts, _ = cv2.findContours(scl.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    pts = np.vstack(cnts); cv2.fillConvexPoly(hull, cv2.convexHull(pts), 1)
    hull = cv2.dilate(hull, np.ones((15, 15))) > 0
    inner = cv2.erode((filled & hull).astype(np.uint8), np.ones((7, 7))) > 0
    pup = inner & dk
    npn, lp, sp, cp = cv2.connectedComponentsWithStats(pup.astype(np.uint8))
    blobs = [(sp[j, 4], cp[j][0], j) for j in range(1, npn) if sp[j, 4] > 0.08 * ar]
    col = (0, 200, 0)
    if len(blobs) >= 2:
        blobs.sort(key=lambda b: b[1])
        kept = blobs[0] if keep == 'left' else blobs[-1]
        whitecol = np.median(img[Y0:Y1, X0:X1][scl], axis=0)
        for b in blobs:
            if b is kept:
                continue
            gone = cv2.dilate((lp == b[2]).astype(np.uint8), np.ones((3, 3))) > 0
            gone &= inner
            img[Y0:Y1, X0:X1][gone] = whitecol
            dbg[Y0:Y1, X0:X1][gone] = (0, 0, 255)
        fixed += 1; col = (0, 0, 255)
    cv2.rectangle(dbg, (X0, Y0), (X1, Y1), col, 2)
    print(f'eye at ({x},{y}) {w}x{h}: {len(blobs)} pupil blob(s)')
if '--dry' not in sys.argv:
    cv2.imwrite(out, img)
cv2.imwrite('/tmp/pupils_dbg.png', dbg)
print('eyes fixed:', fixed)
