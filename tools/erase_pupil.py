"""Erase an extra pupil inside an eye, keeping the eye's outline.
usage: python3 tools/erase_pupil.py <sheet.png> x0,y0,x1,y1 [x0,y0,x1,y1 ...]
In each box, dark pixels more than 3 px from any skin pixel (not dark, not white) are painted with the eye's white:
that clears the pupil and leaves the outline ring (which touches the skin) in place. Writes the sheet in place."""
import sys, cv2, numpy as np
p = sys.argv[1]; img = cv2.imread(p)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV); V, S = hsv[:, :, 2].astype(int), hsv[:, :, 1].astype(int)
H_ = hsv[:, :, 0].astype(int)
dark = V < 110; white = (V > 205) & (S < 45); skin = (S > 35) & (V > 140) & (H_ < 30)
dist = cv2.distanceTransform((~skin).astype(np.uint8), cv2.DIST_L2, 3)
for box in sys.argv[2:]:
    x0, y0, x1, y1 = map(int, box.split(','))
    sub = (slice(y0, y1), slice(x0, x1))
    wcol = np.median(img[sub][white[sub]], axis=0) if white[sub].any() else np.array([250, 250, 250])
    m = dark[sub] & (dist[sub] > 3.0)
    # also the grey anti-aliased fringe around the pupil
    fringe = cv2.dilate(m.astype(np.uint8), np.ones((3, 3))) > 0
    fringe &= ~white[sub] & (dist[sub] > 2.0)
    img[sub][m | fringe] = wcol
    print(box, 'painted', int((m | fringe).sum()))
cv2.imwrite(p, img)
