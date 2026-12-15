"""Paçoca layered puppet, step 1 (2026-12-13): cut heads + mouths from the green Canva sheets,
put every mouth on every head, write talk frames + a contact sheet.
Sources (public/kit3/src): pacoca_heads.png (Canva MAHdqoOSczQ, 12 mouthless heads, 4x3)
                           pacoca_mouths.png (Canva MAHdqiFYfvI, A B C / D E F / G H X)
Out: public/kit3/pac_head_<i>.png, pac_mouth_<V>.png, public/kit2/talk_pac3h_<expr>_<V>.png, out/pac_contact.png
Only the mouth changes between frames of one expression: same head pixels, same place."""
import json, os, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from kit3_cut import key, parts

S = 'public/kit3/src/'; K3 = 'public/kit3/'; K2 = 'public/kit2/'
EXPR = ['neutral', 'happy', 'scared', 'suspicious', 'sad', 'determined', 'angry', 'shocked', 'smug', 'embarrassed', 'unimpressed', 'excited',
        'blink', 'look_left', 'look_right']   # last 3 derived from the neutral head (tools/derive_eyes.py, pacoca_blink.png)
VIS = 'ABCDEFGHX'
MOUTH_W = 2.2      # closed-mouth (A) line width = MOUTH_W x nose width
MOUTH_DY = 0.55    # gap nose bottom -> mouth line, in nose heights
os.makedirs(K2, exist_ok=True); os.makedirs('out', exist_ok=True)


from kit_pac_lib import over, resize


def nose(h):
    """the black nose: biggest solid dark blob in the middle band of the face"""
    H, W = h.shape[:2]
    d = (h[..., :3].max(2) < 60) & (h[..., 3] > 200)
    band = np.zeros_like(d); band[int(H*0.45):int(H*0.85), int(W*0.3):int(W*0.7)] = True
    solid = ndi.binary_opening(d & band, iterations=3)
    lab, k = ndi.label(solid); i = np.argmax(ndi.sum(solid, lab, range(1, k+1))) + 1
    ys, xs = np.nonzero(lab == i)
    return xs.mean(), ys.min(), ys.max(), xs.max() - xs.min() + 1


def mouth_ink(c):
    """keep only the mouth drawing inside the fur patch: drop the patch fill and its outer outline"""
    patch = ndi.binary_fill_holes(c[..., 3] > 128)
    inner = ndi.binary_erosion(patch, iterations=14)          # outline of the patch is ~8 px
    fur = np.median(c[inner & (c[..., 3] > 250)][:, :3], 0)
    dist = np.sqrt(((c[..., :3] - fur) ** 2).sum(2))
    ink = np.clip((dist - 30) / 30, 0, 1) * inner
    core = ink > 0.5; lab, k = ndi.label(core)
    sz = ndi.sum(core, lab, range(1, k + 1)); ink *= np.isin(lab, [j + 1 for j in range(k) if sz[j] > 40])
    solid = ndi.binary_fill_holes(ndi.binary_closing(ink > 0.5, iterations=2))
    alpha = np.maximum(ink, ndi.binary_erosion(solid, iterations=1).astype(np.float32))
    m = c.copy(); m[..., 3] = alpha * 255
    ys, xs = np.nonzero(alpha > 0.3)
    return m[ys.min()-3:ys.max()+4, xs.min()-3:xs.max()+4], (xs.min(), xs.max())


# heads
heads = parts(key(S + 'pacoca_heads.png'), 12, rows=3)
assert len(heads) == 12
# head 2 (happy) from the fixed sheet (Canva MAHdqplfcuo): closed happy eyes, floppy + pointed ear
heads[1] = parts(key(S + 'pacoca_heads_v3.png'), 12, rows=3)[1]
def fur_med(h):
    c = h[..., :3]; m = (h[..., 3] > 250) & (c.max(2) > 120) & (c.max(2) - c.min(2) > 60)   # saturated orange only
    return np.median(c[m], 0)
_k = fur_med(heads[0]) / fur_med(heads[1])                 # v3 sheet came out brighter: match the other heads
_c = heads[1][..., :3]; _w = np.clip((_c.max(2) - _c.min(2) - 30) / 60, 0, 1)[..., None]   # only coloured pixels, not black/white
heads[1][..., :3] = _c * (1 - _w) + np.clip(_c * _k, 0, 255) * _w
# blink / glances: made from the neutral head itself so the eyes match exactly (2026-12-15)
heads += parts(key(S + 'pacoca_blink.png'), 4, rows=2)[:3]
# mouths
cells = parts(key(S + 'pacoca_mouths.png'), 9, rows=3)
mouths = []
for c in cells:
    m, _ = mouth_ink(c)
    mouths.append(m)
for v, m in zip(VIS, mouths):
    Image.fromarray(m.clip(0, 255).astype(np.uint8)).save(f'{K3}pac_mouth_{v}.png')
lineA = mouths[0].shape[1] - 6                       # width of the closed-mouth line

meta = {}
contact_rows = []
for i, (e, h) in enumerate(zip(EXPR, heads)):
    Image.fromarray(h.clip(0, 255).astype(np.uint8)).save(f'{K3}pac_head_{i}.png')
    nx, ntop, nbot, nw = nose(h)
    sc = MOUTH_W * nw / lineA
    cy = nbot + MOUTH_DY * (nbot - ntop)                 # where the closed line sits
    hx = np.nonzero((h[..., 3] > 128).any(0))[0]
    meta[e] = dict(nose=[round(nx), int(ntop), int(nbot), int(nw)], scale=round(sc, 3), headw=int(hx.max() - hx.min()))
    # chin: first outline pixel straight below the mouth line
    col = (h[:, int(nx), :3].max(1) < 70) & (h[:, int(nx), 3] > 200)
    chin = int(cy) + 4 + int(np.argmax(col[int(cy) + 4:]))
    meta[e]['chin'] = chin
    row = []
    for v, m in zip(VIS, mouths):
        ms = resize(m, sc)
        # line-type mouths (A, X): centre on the line; open mouths: top edge just under the line position
        y = round(cy - ms.shape[0] / 2) if v in 'AX' else round(cy - ms.shape[0] * 0.28)
        room = chin - 8 - y                                    # keep a fur gap above the chin outline
        if ms.shape[0] > room:
            k = room / ms.shape[0]; ms = resize(m, sc * k)
            y = round(cy - ms.shape[0] * 0.28)
        f = h.copy(); over(f, ms, round(nx - ms.shape[1] / 2), y)
        Image.fromarray(f.clip(0, 255).astype(np.uint8)).save(f'{K2}talk_pac3h_{e}_{v}.png')
        row.append(f)
    contact_rows.append(row)
json.dump(meta, open(K3 + 'pac_meta.json', 'w'), indent=1)

# contact sheet on mid-grey (shows halos), small cells
cw = 150
rows = []
for row in contact_rows:
    cellsimg = []
    for f in row:
        im = Image.fromarray(f.clip(0, 255).astype(np.uint8)); im.thumbnail((cw, cw), Image.LANCZOS)
        bg = Image.new('RGBA', (cw, cw), (128, 128, 128, 255)); bg.alpha_composite(im, ((cw - im.width)//2, (cw - im.height)//2))
        cellsimg.append(bg)
    r = Image.new('RGBA', (cw * 9, cw)); [r.paste(c, (k * cw, 0)) for k, c in enumerate(cellsimg)]; rows.append(r)
sheet = Image.new('RGBA', (cw * 9, cw * len(rows))); [sheet.paste(r, (0, k * cw)) for k, r in enumerate(rows)]
sheet.convert('RGB').save('out/pac_contact.png')
print('ok', meta['neutral'])
