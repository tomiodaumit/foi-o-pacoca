"""Ep. 5 (user 2026-12-16: "he is supposed to be wearing briefs (cueca)"): Canva refuses to draw underwear (2 tries
flagged by its safety filter), so the boxers in the flashback still are turned into white briefs here: the boxer legs
become bare thighs (the thigh edges below the hem extended up), with a high-cut leg opening, the rest recoloured white.
usage: python3 tools/briefs_davi.py  (after tools/still_davi_boxers.py) -> talk_davi23f9_boxers_X.png in place"""
import numpy as np, cv2
P = 'public/kit2/talk_davi23f9_boxers_X.png'
a = cv2.imread(P, -1); b = a[..., :3].astype(int); al = a[..., 3]
blue = (al > 0) & (b[..., 0] > b[..., 2] + 40) & (b[..., 0] > 150)
ys, xs = np.nonzero(blue); X0, X1, Y0, Y1 = xs.min(), xs.max(), ys.min(), ys.max()
dark = (al > 128) & (b.max(2) < 90)
def edges(y):                                   # the 4 thigh outline x's on a row below the hem
    d = np.nonzero(dark[y, X0 - 20:X1 + 20])[0] + X0 - 20
    g = np.split(d, np.nonzero(np.diff(d) > 3)[0] + 1); c = [int(np.mean(q)) for q in g if len(q)]
    return c[0], c[1], c[-2], c[-1]
ya, yb = Y1 + 12, Y1 + 45
ea, eb = np.array(edges(ya)), np.array(edges(yb)); slope = (ea - eb) / (yb - ya)        # per px going UP
skin = np.median(a[ya + 5:yb, ea[0] + 8:ea[1] - 8, :3].reshape(-1, 3), 0).astype(np.uint8)
top = Y0 + 30                                   # below the waistband
cx = (ea[1] + ea[2]) / 2; crotch = Y0 + int((Y1 - Y0) * 0.62); hip = Y0 + int((Y1 - Y0) * 0.30)
out = a.copy()
_t = np.nonzero(blue[Y0 + 12])[0]
TL, TR = int(_t.min()) - 2, int(_t.max()) + 2  # hip width = the waistband's ends (the arm hangs right next to the torso)
def clampLR(Lo, Ro, y):
    if y < crotch:
        f = (y - Y0) / max(1, crotch - Y0); Lo = max(Lo, int(TL + (Lo - TL) * f)); Ro = min(Ro, int(TR + (Ro - TR) * f))
    return Lo, Ro
W = 3
for y in range(top, Y1 + 12):
    up = ya - y; Lo, Li, Ri, Ro = (ea + slope * up).round().astype(int); Lo, Ro = clampLR(Lo, Ro, y)
    row = out[y]
    # clear the old shorts on this row (keep the hand/basket: only blue/dark/near-blue pixels inside the shorts box)
    for x in range(X0 - 6, X1 + 7):
        p = b[y, x]
        if blue[y, x] or (dark[y, x] and X0 - 6 <= x <= X1 + 6 and not (x > Ro + 4 and y < Y1 - 5 and x > cx + 60 and not blue[y, x - 3])):
            row[x] = 0
    legs = [(Lo, Li), (Ri, Ro)] if y > crotch else [(Lo, Ro)]
    for l, r in legs:
        row[l:r + 1, :3] = skin; row[l:r + 1, 3] = 255
        row[l - W // 2:l + W - W // 2, :3] = 20; row[l - W // 2:l + W - W // 2, 3] = 255
        row[r - W // 2:r + W - W // 2, :3] = 20; row[r - W // 2:r + W - W // 2, 3] = 255
# keep the hand (skin pixels right of the hip that were there before) and the basket (left, above the crotch)
handskin = (b[..., 2] > 200) & (b[..., 1] > 110) & (b[..., 1] < 215) & (b[..., 0] < 170) & (b[..., 2] - b[..., 0] > 70)
keep = (al > 0) & handskin & (np.arange(a.shape[1])[None, :] > X1 - 30)
keep |= (al > 0) & ~blue & (np.arange(a.shape[1])[None, :] < X0 + 30) & (np.arange(a.shape[0])[:, None] < crotch)
keep[:top] = False; keep[Y1 + 12:] = False
out[keep] = a[keep]
# the briefs: inside the silhouette, above the high-cut leg openings
def yopen(x):
    Lo, Ro = ea[0] + slope[0] * (ya - hip), ea[3] + slope[3] * (ya - hip)
    u = abs(x - cx) / max(1, (cx - Lo) if x < cx else (Ro - cx)); u = min(u, 1)
    return crotch + 18 - (crotch + 18 - hip) * u ** 1.4
H, Wd = out.shape[:2]
for x in range(X0 - 6, X1 + 7):
    yo = int(yopen(x))
    for y in range(Y0, min(yo, Y1 + 12)):
        if out[y, x, 3] == 0: continue
        if keep[y, x]: continue
        o = a[y, x, :3].astype(int)
        if blue[y, x]:  # recolour blue cloth to white, keeping its shading and seams
            v = int(o.max()); out[y, x, :3] = (min(255, v + 10), min(255, v + 10), min(255, v + 8))
        elif y >= top and tuple(out[y, x, :3]) == tuple(skin):
            out[y, x, :3] = (246, 246, 244)
    for y in range(max(Y0, yo - 1), yo + 2):  # leg-opening line
        if out[y, x, 3] and not keep[y, x]: out[y, x, :3] = 20
# clean-up: everything in the shorts box outside the body silhouette goes (old antialiased edges), except the hand and
# the basket; the briefs get their side outlines back
for y in range(Y0, Y1 + 12):
    up = ya - y; Lo, Li, Ri, Ro = (ea + slope * up).round().astype(int); Lo, Ro = clampLR(Lo, Ro, y)
    for x in range(X0 - 8, X1 + 9):
        if keep[y, x] and not (x > cx and x <= Ro + 1): continue             # hand pixels only right of the thigh
        inside = Lo - 1 <= x <= Ro + 1 and (y <= crotch or not (Li + 1 < x < Ri - 1))
        if y < top and not blue[y, x] and not inside: continue          # waistband rows: only trim the cloth
        if not inside: out[y, x] = 0
        elif y >= int(yopen(x)) + 2:                                      # thigh: only skin and outline
            if out[y, x, :3].max() > 60 and tuple(out[y, x, :3]) != tuple(skin): out[y, x, :3] = skin; out[y, x, 3] = 255
    if top <= y <= Y1 + 11:
        for xe in (Lo, Ro):
            if xe < cx and keep[y, xe - 3:xe + 4].any(): continue          # don't draw over the basket
            out[y, xe - 1:xe + 2, :3] = 20; out[y, xe - 1:xe + 2, 3] = 255
# the hand lost its left outline where the shorts used to be: outline hand pixels that now border empty space
hm = keep & (np.arange(a.shape[1])[None, :] > cx) & (out[..., 3] > 0)
hole = out[..., 3] == 0
edge = hm & (np.roll(hole, 1, 1) | np.roll(hole, 2, 1) | np.roll(hole, -1, 1))
edge[:top] = False
out[edge, :3] = 20; out[edge, 3] = 255
cv2.imwrite(P, out); print('briefs written', X0, X1, Y0, Y1, 'skin', skin)
