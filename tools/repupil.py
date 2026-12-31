"""Redraw round cartoon eyes from measured geometry: ONE pupil looking a chosen way, eyelid line kept, stray
outer rings (old outlines, eye-bag leftovers) painted skin.
usage: python3 tools/repupil.py <sheet> <out> <left|right|center> EYE [EYE ...] [--rp=6.5]
EYE = cx,cy,r                       round open eye (outline circle centre and radius, in sheet px)
EYE = cx,cy,r,lx1,ly1,lx2,ly2       half-lidded eye: the lid line from (lx1,ly1) to (lx2,ly2); above it is skin
Measure on a 6x gridded zoom (eyegrid). The black outline circle itself is left as drawn."""
import sys
import numpy as np
import cv2

args = [a for a in sys.argv[1:] if not a.startswith('--')]
opt = dict(a[2:].split('=') for a in sys.argv[1:] if a.startswith('--'))
RP = float(opt.get('rp', 6.5))
src, out, way = args[0], args[1], args[2]
eyes = [[float(v) for v in e.split(',')] for e in args[3:]]
im = cv2.imread(src)
H, W = im.shape[:2]
S = 8
for e in eyes:
    cx, cy, r = e[:3]; lid = e[3:] if len(e) == 7 else None
    x0, y0 = int(cx - r - 10), int(cy - r - 10); x1, y1 = int(cx + r + 11), int(cy + r + 11)
    reg = im[y0:y1, x0:x1].copy()
    ff = reg.astype(int)
    Y, X = np.mgrid[0:reg.shape[0], 0:reg.shape[1]]
    d = np.hypot(X - (cx - x0), Y - (cy - y0))
    # skin colour from the ring just outside the eye
    band = (d > r + 2) & (d < r + 9)
    skinlike = (ff[..., 2] > 215) & (ff[..., 1] > 170) & (ff[..., 0] > 120)
    skin = np.median(reg[band & skinlike], axis=0).astype(int)
    # 1. stray rings outside: orange/brown, not black, not skin → skin
    orange = (np.abs(ff - skin).sum(2) > 40) & (ff.max(2) > 110) & ~((ff.min(2) > 225))
    reg[(d > r + 1.8) & (d < r + 9) & orange] = skin
    # 2. interior, drawn at 8x for smooth edges
    big = cv2.resize(reg, (reg.shape[1] * S, reg.shape[0] * S), interpolation=cv2.INTER_NEAREST)
    C = (int((cx - x0) * S), int((cy - y0) * S))
    ri = int((r - 2.4) * S)
    inner = np.zeros(big.shape[:2], np.uint8); cv2.circle(inner, C, ri, 255, -1, cv2.LINE_AA)
    BY, BX = np.mgrid[0:big.shape[0], 0:big.shape[1]]
    if lid:
        lx1, ly1, lx2, ly2 = [(v - o) * S for v, o in zip(lid, (x0, y0, x0, y0))]
        k = (ly2 - ly1) / (lx2 - lx1); lidy = ly1 + k * (BX - lx1)
        above = BY < lidy
    else:
        above = np.zeros(big.shape[:2], bool)
    a = inner / 255.0
    col = np.where(above[..., None], skin[None, None, :], np.array([255, 255, 255])[None, None, :])
    big = (big * (1 - a[..., None]) + col * a[..., None])
    # pupil
    if way == 'left': px = cx - r + 2.4 + RP + 1.2
    elif way == 'right': px = cx + r - 2.4 - RP - 1.2
    else: px = cx
    if lid:
        lyc = ly1 / S + y0 + k * (px - (lx1 / S + x0))
        py = lyc + RP * 0.75
        # keep the pupil inside the circle
        while np.hypot(px - cx, py - cy) > r - 2.4 - RP * 0.6: px += 0.5 if way == 'left' else -0.5 if way == 'right' else 0; py -= 0.0; break
    else:
        py = cy + 1
    pm = np.zeros(big.shape[:2], np.uint8)
    cv2.circle(pm, (int((px - x0) * S), int((py - y0) * S)), int(RP * S), 255, -1, cv2.LINE_AA)
    pa = (pm / 255.0) * a * (~above)
    big = big * (1 - pa[..., None]) + np.array([18, 18, 18]) * pa[..., None]
    if lid:
        cv2.line(big, (int(lx1 - 2 * S), int(ly1 - 2 * S * k)), (int(lx2 + 2 * S), int(ly2 + 2 * S * k)), (18, 18, 18), int(3.2 * S), cv2.LINE_AA)
    big = big.astype(np.uint8)
    small = cv2.resize(big, (reg.shape[1], reg.shape[0]), interpolation=cv2.INTER_AREA)
    keep = d > r - 1.6                                   # outline and outside: from the cleaned region
    small[keep] = reg[keep]
    if lid:                                              # the lid line drawn across must survive up to the outline
        lm = np.zeros(reg.shape[:2], np.uint8)
        cv2.line(lm, (int(lid[0] - x0), int(lid[1] - y0)), (int(lid[2] - x0), int(lid[3] - y0)), 255, 3)
        small[(lm > 0) & (d <= r - 1.4)] = cv2.resize(big, (reg.shape[1], reg.shape[0]), interpolation=cv2.INTER_AREA)[(lm > 0) & (d <= r - 1.4)]
    im[y0:y1, x0:x1] = small
cv2.imwrite(out, im)
print('ok', out, len(eyes), 'eyes')
