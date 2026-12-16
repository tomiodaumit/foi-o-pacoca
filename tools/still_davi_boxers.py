"""Ep. 5 flashback still: Davi in boxers at the air fryer (Canva MAHd5kOF5jQ, right pose), with his own head placed the
way kit_char_body places it (same head scale as his puppet, head cut at the jaw, chin on the neck stub).
It's a silent shot (Paçoca narrates), so it's one still, not a talking pose.
usage: python3 tools/still_davi_boxers.py [expr] -> public/kit2/talk_davi23f9_boxers_X.png"""
import sys, os, json, numpy as np, cv2
sys.path.insert(0, os.getcwd())
from scipy import ndimage as ndi
from PIL import Image
sys.argv = [sys.argv[0], 'davi2'] + sys.argv[1:]
import kit_char_body as K
from kit_char_body import key_strict
from kit3_cut import parts

expr = sys.argv[2] if len(sys.argv) > 2 else 'smug'
st = K.setup('davi2'); meta = json.load(open('public/kit3/davi2_meta.json'))
sheet = cv2.imread('public/kit3/src/davi3_bodies_c.png')
tmp = '/tmp/davi_boxers_sheet.png'
cv2.imwrite(tmp, cv2.resize(sheet, None, fx=0.94, fy=0.94, interpolation=cv2.INTER_AREA))
b = parts(key_strict(tmp), 2, rows=1)[1].astype(np.float32)            # RGBA, the boxers pose
c, a = b[..., :3], b[..., 3] > 128
skin = a & (c[..., 0] > 200) & (c[..., 0] - c[..., 2] > 40) & (c[..., 1] > 120)
top = np.nonzero(a.any(1))[0].min()
# neck stub = the skin at the very top of the body (rows top .. top+40), centred
cols = np.nonzero(skin[top + 4])[0]; ncx = (cols.min() + cols.max()) / 2
h = np.asarray(Image.open(f'public/kit2/talk_davi23h_{expr}_X.png').convert('RGBA')).astype(np.float32)
sc = st['k'] * st['ref_head_w'] / meta[expr]['headw']
hs = cv2.resize(h, None, fx=sc, fy=sc, interpolation=cv2.INTER_AREA)
cut = round((meta[expr]['chin'] + 16) * sc); hs[cut:, :, 3] = 0           # jaw cut, as in kit_char_body (jaw_cut=16)
hm = hs[..., 3] > 128; hx = np.nonzero(hm.any(0))[0]; hcx = (hx.min() + hx.max()) / 2
chin = meta[expr]['chin'] * sc
PAD = 400
H, W = b.shape[0] + PAD, b.shape[1] + 200
f = np.zeros((H, W, 4), np.float32)
def over(dst, src, x, y):
    x, y = int(round(x)), int(round(y)); hh, ww = src.shape[:2]
    y0, x0 = max(0, y), max(0, x); y1, x1 = min(dst.shape[0], y + hh), min(dst.shape[1], x + ww)
    s = src[y0 - y:y1 - y, x0 - x:x1 - x]; al = s[..., 3:4] / 255
    dst[y0:y1, x0:x1, :3] = s[..., :3] * al + dst[y0:y1, x0:x1, :3] * (1 - al)
    dst[y0:y1, x0:x1, 3] = np.maximum(dst[y0:y1, x0:x1, 3], s[..., 3])
over(f, b, 100, PAD)
over(f, hs, 100 + ncx - hcx, PAD + top + 14 - chin)                      # chin just over the top of the neck stub
ys, xs = np.nonzero(f[..., 3] > 0)
f = f[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
Image.fromarray(f.clip(0, 255).astype(np.uint8), 'RGBA').save('public/kit2/talk_davi23f9_boxers_X.png')
print('wrote public/kit2/talk_davi23f9_boxers_X.png', f.shape)
