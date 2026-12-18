"""Find each whole drawing's nose from its eyes, for whole_puppet.py's --nose<i>= option (characters whose nose the
kit's own finder misses, e.g. Neide under a big sun hat, nº 11).
The eyes are the two biggest white blobs in the top half; the nose is the biggest closed outline (a hole in the
dark lines) between the eyes' centres, just below them.
usage: python3 tools/nose_from_eyes.py <sheet.png> <n>   → prints --nose0=x,top,bottom,width ... (sheet-figure coords)"""
import sys
import numpy as np
from scipy import ndimage as ndi
sys.path[:0] = ['tools', '.']
from kit3_cut import parts
from kit_pac_lib import key_strict

sheet, n = sys.argv[1], int(sys.argv[2])
out = []
for i, f in enumerate(parts(key_strict(sheet), n, rows=1)):
    c = f[..., :3]; al = f[..., 3] > 200
    ys = np.nonzero(al.any(1))[0]; top, bot = ys.min(), ys.max(); half = top + (bot - top) // 2
    white = (c.min(2) > 225) & al; white[half:] = False
    lab, k = ndi.label(white); sz = ndi.sum(np.ones_like(lab), lab, range(1, k + 1))
    eyes = []
    for j in np.argsort(sz)[::-1][:6] + 1:
        yy, xx = np.nonzero(lab == j)
        if len(yy) < 150: continue
        eyes.append((len(yy), xx.mean(), yy.mean(), yy.max(), xx.max() - xx.min()))
    # the eye pair: the two biggest blobs at about the same height
    eyes.sort(reverse=True); pair = None
    for a in range(len(eyes)):
        for b in range(a + 1, len(eyes)):
            if abs(eyes[a][2] - eyes[b][2]) < 40 and abs(eyes[a][1] - eyes[b][1]) > 30:
                pair = (eyes[a], eyes[b]); break
        if pair: break
    assert pair, f'figure {i}: eyes not found'
    xl, xr = sorted([pair[0][1], pair[1][1]]); ey = max(pair[0][3], pair[1][3]); ew = (pair[0][4] + pair[1][4]) / 2
    # the nose: Canva draws it as a skin-coloured outlined ball with a small white highlight; the highlight is the
    # small white blob between the eyes just below them. From it, walk to the outline: down, up, left and right.
    win = np.zeros(al.shape, bool); win[int(ey - 0.5 * ew):int(ey + 0.9 * ew), int(xl):int(xr) + 1] = True
    hl = (c.min(2) > 215) & al & win
    for e in pair: pass
    lab, k = ndi.label(hl); best = None
    for j in range(1, k + 1):
        yy, xx = np.nonzero(lab == j)
        if len(yy) < 6 or len(yy) > 0.3 * min(pair[0][0], pair[1][0]): continue    # not an eye
        if best is None or yy.mean() > best[2].mean() * 0 and len(yy) > best[0]: best = (len(yy), xx, yy)
    assert best, f'figure {i}: nose highlight not found'
    _, hx, hy = best; cx = int(hx.mean()); cy = int(hy.max()) + 3
    dark = (c.max(2) < 100) & al
    def walk(y, x, dy, dx):
        while 0 < y < al.shape[0] - 1 and 0 < x < al.shape[1] - 1 and not dark[y, x]: y += dy; x += dx
        return y, x
    nb = walk(cy, cx, 1, 0)[0]; nt = walk(int(hy.min()), cx, -1, 0)[0]
    my = (nt + nb) // 2; lx = walk(my, cx, 0, -1)[1]; rx = walk(my, cx, 0, 1)[1]
    xx = np.array([lx, rx]); yy = np.array([nt, nb])
    out.append(f'--nose{i}={int(xx.mean())},{yy.min()},{yy.max()},{xx.max() - xx.min()}')
print(' '.join(out))
