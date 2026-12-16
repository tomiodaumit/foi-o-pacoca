"""Make gaze / blink heads FROM a character's approved neutral head, so the eyes match exactly
(user 2026-12-15: Neide's Canva-made extra heads had different eyes from her originals: "they don't match").
Works on heads with white eyes + black pupils. Pupils are moved inside the eye (look left/right/up/down);
a blink fills the eye with skin and draws a closed-lid line in the outline weight.
usage: python3 tools/derive_eyes.py <sheet.png> <head index (reading order)> <out.png> <expr,expr,expr,expr>
  expr: look_left look_right look_up look_down blink same at_left at_right (at_*: level, from any start)
Output: a 2x2 green sheet at the SAME scale as the source (no rescaling needed before stacking)."""
import sys, cv2, numpy as np
from scipy import ndimage as ndi

src, idx, out, exprs = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4].split(',')
LID = '--no-lid' not in sys.argv
HULL = '--hull' in sys.argv      # --hull: eye = convex hull of the white (pupil touching the lid)   # --no-lid: half-lidded eyes (Paçoca) already have the lid line to close on
a = cv2.imread(src)
green = (a[..., 1] > 180) & (a[..., 2] < 120) & (a[..., 0] < 120)
k, lab, st, _ = cv2.connectedComponentsWithStats((~green).astype(np.uint8))
heads = sorted([s for s in st[1:] if s[4] > 5000], key=lambda s: (s[1] // 300, s[0]))
x, y, w, h, _ = heads[idx]
pad = 20
head = a[max(0, y - pad):y + h + pad, max(0, x - pad):x + w + pad].copy()

# eyes: big white blobs in the upper 2/3 of the face; eye region = white + the pupil hole inside it
white = (head.min(2) > 225)
wl, wn = ndi.label(white)
sizes = ndi.sum(white, wl, range(1, wn + 1))
cands = [i + 1 for i in np.argsort(sizes)[::-1][:6] if sizes[i] > 400]
eyes = []
for i in cands:
    m = ndi.binary_fill_holes(wl == i)
    if HULL:                                   # pupils touching the lid (up-looking faces) aren't holes: use the hull
        yy, xx = np.nonzero(m); hm = np.zeros(m.shape, np.uint8)
        cv2.fillConvexPoly(hm, cv2.convexHull(np.column_stack([xx, yy]).astype(np.int32)), 1)
        m = ndi.binary_erosion(hm.astype(bool), iterations=1)
    ys, xs = np.nonzero(m)
    if ys.mean() < head.shape[0] * 0.75 and len(eyes) < 2:
        eyes.append(m)
assert len(eyes) == 2, 'could not find 2 eyes'
dark = head.max(2) < 70
# outline thickness: median dark run across the head outline at mid height
row = dark[head.shape[0] // 2]; runs = np.diff(np.flatnonzero(np.diff(np.r_[0, row.astype(int), 0])))[::2]
thick = int(np.clip(np.median(runs) if len(runs) else 6, 4, 12))
skin = np.median(head[(head.max(2) - head.min(2) > 40) & (head[..., 2] > 150) & (head[..., 2] > head[..., 0] + 40)], 0)


def make(expr):
    o = head.copy()
    for m in eyes:
        ys, xs = np.nonzero(m); ew, eh = xs.max() - xs.min(), ys.max() - ys.min()
        pupil = ndi.binary_dilation(m & dark, iterations=3) & m     # incl. the soft grey rim (left a ghost ring)
        inner = ndi.binary_erosion(m, iterations=max(2, thick // 2))
        if expr == 'blink':
            # eye = convex hull of the white (it wraps the pupil), grown over the lower eye outline too, so only the
            # upper lid line is left: that line IS the closed eye (half-lidded eyes like Paçoca's)
            y0 = ys.min()
            hull = np.zeros(m.shape, np.uint8)
            cv2.fillConvexPoly(hull, cv2.convexHull(np.column_stack([xs, ys]).astype(np.int32)), 1)
            fill = ndi.binary_dilation(hull.astype(bool), iterations=thick + 2)
            fill[:max(0, y0 - 2)] = False            # keep the upper lid line (dark rows just above the white)
            o[fill] = skin
            # closed lid: a gentle downward arc across the eye's middle, in outline weight
            cx, cy = int(xs.mean()), int(ys.mean() + eh * 0.12)
            if not LID:   # redraw the closed lid in full outline weight (the fill thinned it)
                cv2.ellipse(o, (int(xs.mean()), int(ys.min()) - thick), (int(ew * 0.55), max(3, int(eh * 0.12))), 0, 0, 180, (20, 20, 20), thick, cv2.LINE_AA)
            if LID: cv2.ellipse(o, (cx, cy), (int(ew * 0.48), int(eh * 0.22)), 0, 0, 180, (20, 20, 20), thick, cv2.LINE_AA)
            continue
        if expr == 'same' or not pupil.any():
            continue
        dx = {'look_left': -0.26, 'look_right': 0.26}.get(expr, 0) * ew
        dy = {'look_up': -0.24, 'look_down': 0.24}.get(expr, 0) * eh
        py, px = np.nonzero(pupil); cols = o[py, px].copy()
        if expr in ('at_left', 'at_right'):        # pupil to the eye's left/right middle, level (from an up-looking face)
            dx = xs.mean() + (-0.22 if expr == 'at_left' else 0.22) * ew - px.mean()
            dy = ys.mean() + 0.04 * eh - py.mean()
        o[ndi.binary_erosion(m, iterations=thick) | pupil & ~ndi.binary_erosion(~m, iterations=1)] = 255
        o[pupil & inner] = 255
        ny, nx = (py + dy).round().astype(int), (px + dx).round().astype(int)
        ok = (ny >= 0) & (ny < o.shape[0]) & (nx >= 0) & (nx < o.shape[1])
        ny, nx, cols = ny[ok], nx[ok], cols[ok]
        keep = inner[ny, nx]                       # the pupil stays inside the eye
        o[ny[keep], nx[keep]] = cols[keep]
    return o


tiles = [make(e) for e in exprs]
H, W = head.shape[:2]; gap = 60
sheet = np.zeros((2 * H + 3 * gap, 2 * W + 3 * gap, 3), np.uint8); sheet[:] = (0, 255, 0)
for i, t in enumerate(tiles):
    r, c = divmod(i, 2)
    tile = t.copy(); g2 = (tile[..., 1] > 180) & (tile[..., 2] < 120) & (tile[..., 0] < 120)
    sheet[gap + r * (H + gap):gap + r * (H + gap) + H, gap + c * (W + gap):gap + c * (W + gap) + W] = tile
cv2.imwrite(out, sheet)
print('wrote', out, 'outline', thick, 'px, skin', skin.round())
