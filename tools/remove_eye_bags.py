"""Remove the darker 'eye bag' shading Canva paints around a character's eyes.
usage: python3 tools/remove_eye_bags.py <sheet.png> [--rows=y0,y1]
Finds every eye (white sclera blob of eye size, holes filled, plus its outline), takes a ring 2-14 px around it, and
inside that ring paints skin-hue pixels that are darker than the face's own skin (but not black lines: eyelids, brows,
lashes, stubble dots stay) with the skin colour sampled around the eye. Writes the sheet in place; /tmp/bags_dbg.png."""
import sys, cv2, numpy as np
p = sys.argv[1]; opt = dict((a[2:].split('=') + [''])[:2] for a in sys.argv[2:] if a.startswith('--'))
img = cv2.imread(p); H, W = img.shape[:2]
y0, y1 = map(int, opt.get('rows', f'0,{H}').split(','))
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV); Hh, S, V = [hsv[:, :, i].astype(int) for i in range(3)]
white = ((V > 205) & (S < 45)).astype(np.uint8); white[:y0] = 0; white[y1:] = 0
n, lab, st, _ = cv2.connectedComponentsWithStats(white)
dbg = img.copy(); total = 0
for i in range(1, n):
    x, y, w, h, ar = st[i]
    if ar < 200 or w > 120 or h > 120 or w < 15 or h < 12:
        continue
    pad = 22; X0, Y0, X1, Y1 = max(0, x - pad), max(0, y - pad), min(W, x + w + pad), min(H, y + h + pad)
    sub = (slice(Y0, Y1), slice(X0, X1))
    eye = (lab[sub] == i).astype(np.uint8)
    hull = np.zeros_like(eye); cnts, _ = cv2.findContours(eye, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cv2.fillConvexPoly(hull, cv2.convexHull(np.vstack(cnts)), 1)
    hull = cv2.dilate(hull, np.ones((5, 5)))                      # eye + its outline
    ring = (cv2.dilate(hull, np.ones((29, 29))) > 0) & ~(cv2.dilate(hull, np.ones((3, 3))) > 0)
    skinlike = (Hh[sub] < 30) & (S[sub] > 40) & (V[sub] > 120)
    far = (cv2.dilate(hull, np.ones((45, 45))) > 0) & ~(cv2.dilate(hull, np.ones((31, 31))) > 0) & skinlike
    if far.sum() < 30:
        continue
    skin = np.median(img[sub][far], axis=0); sv = np.median(V[sub][far])
    col = np.zeros_like(ring); col[:, max(0, x - X0 - 2):x - X0 + w + 2] = True   # only straight above/below this eye
    dark = ring & col & skinlike & (V[sub] < sv - 10)
    img[sub][dark] = skin; dbg[sub][dark] = (255, 0, 255); total += int(dark.sum())
cv2.imwrite(p, img); cv2.imwrite('/tmp/bags_dbg.png', dbg)
print('painted', total)
