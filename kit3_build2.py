"""Assemble layered Nugget busts from the ORIGINAL faces (2026-12-06).
Order: head (original face, no mouth) -> outfit chest IN FRONT of the chin bottom -> ears on top -> mouth on the muzzle.
Every frame of an outfit/expression uses the same head/body pixels at the same place; only the mouth changes.
-> public/kit2/talk_nug3<o>_<expr>_<A..X,0..4,blink>.png  (o: b bandana, x sweater)"""
import json, shutil, numpy as np
from PIL import Image
from scipy import ndimage as ndi
K3 = 'public/kit3/'; K2 = 'public/kit2/'
EXPR = ['neutral', 'happy', 'scared', 'suspicious', 'sad', 'determined', 'angry', 'shocked', 'smug', 'embarrassed', 'unimpressed', 'excited']  # 6-11 from kit3_heads3.py (2026-12-07)
VIS = 'ABCDEFGHX'
M3 = json.load(open(K3 + 'meta.json'))
def load(p): return np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
def resize(a, s):
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); return np.asarray(im.resize((max(1, round(im.width*s)), max(1, round(im.height*s))), Image.LANCZOS)).astype(np.float32)
def over(dst, src, x, y):
    h, w = src.shape[:2]; H, W = dst.shape[:2]
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = src[y0-y:y1-y, x0-x:x1-x]; d = dst[y0:y1, x0:x1]
    sa = s[..., 3:4] / 255; da = d[..., 3:4] / 255; oa = sa + da * (1 - sa)
    d[..., :3] = np.where(oa > 0, (s[..., :3] * sa + d[..., :3] * da * (1 - sa)) / np.maximum(oa, 1e-6), 0); d[..., 3:4] = oa * 255
# mouth ink from the mouth sheet cells (nose on the patch dropped, freckles dropped)
def cell_nose(c):
    d = (c[..., :3].max(2) < 70) & (c[..., 3] > 200); d[int(c.shape[0]*0.6):] = False
    lab, k = ndi.label(d); i = np.argmax(ndi.sum(d, lab, range(1, k+1))) + 1; ys, xs = np.nonzero(lab == i)
    return xs.mean(), ys.max(), xs.max() - xs.min()
mouths = []
for i in range(9):
    c = load(f'{K3}nug_mcell_{i}.png')
    nx, nb, nw = cell_nose(c)
    solid = c[..., 3] > 250
    cream = np.median(c[solid & (c[..., :3].min(2) > 170)][:, :3], 0)
    dist = np.sqrt(((c[..., :3] - cream) ** 2).sum(2))
    ink = np.clip((dist - 28) / 30, 0, 1) * (c[..., 3] / 255)
    dk = (c[..., :3].max(2) < 70) & (c[..., 3] > 200); dk[int(c.shape[0]*0.6):] = False
    solid = ndi.binary_opening(dk, iterations=4)          # thin lines drop out, the solid nose stays
    nl, _ = ndi.label(solid); nid = np.argmax(ndi.sum(solid, nl, range(1, nl.max() + 1))) + 1
    nosem = ndi.binary_dilation(nl == nid, iterations=6)
    hl = (c[..., :3].min(2) > 200) & ndi.binary_dilation(nl == nid, iterations=6)   # nose highlight
    ink[nosem | hl] = 0
    nys, nxs = np.nonzero(nl == nid); nbot = nys.max(); ncx_ = nxs.mean()
    band = np.abs(np.arange(c.shape[1]) - ncx_) <= 3
    ink[:nbot + 6] = 0
    rows = np.nonzero(((ink > 0.5).sum(1) > 14) & (np.arange(c.shape[0]) > nbot))[0]
    mtop = rows.min() if len(rows) else nbot + 6
    ink[:mtop - 1, band] = 0                                # the head already has the line under the nose
    core = ink > 0.5; lab, k = ndi.label(core)
    sz = ndi.sum(core, lab, range(1, k+1)); ink *= np.isin(lab, [j+1 for j in range(k) if sz[j] > 120])
    # the inside of the mouth (teeth, tongue, dark) is solid, so nothing on the face shows through it
    inner = ndi.binary_fill_holes(ndi.binary_closing(ink > 0.5, iterations=2)) & (c[..., 3] > 200)
    inner = ndi.binary_erosion(inner, iterations=1)
    alpha = np.maximum(ink, inner.astype(np.float32))
    alpha = np.maximum(alpha, ndi.gaussian_filter(inner.astype(np.float32), 0.8) * (c[..., 3] / 255))
    m = c.copy(); m[..., 3] = alpha * 255
    if i in (1, 6):   # teeth shapes: inside the outline, teeth are plain white (no stray gap marks)
        deep = ndi.binary_erosion(inner, iterations=4)
        whiteish = (c[..., :3].min(2) > 150) & inner
        teeth = ndi.binary_dilation(whiteish, iterations=3) & deep
        m[teeth, 0] = 250; m[teeth, 1] = 250; m[teeth, 2] = 250
    pw = np.nonzero((c[..., 3] > 200).any(0))[0]
    mouths.append((m, ncx_, nbot, nw))
meta = json.load(open('src/kit2.json')); made = []
def outfit_info(body):
    bH, bW = body.shape[:2]
    rows = np.nonzero((body[..., 3] > 128).any(1))[0]; stub_top = rows[0]
    span = np.nonzero(body[stub_top + 25, :, 3] > 128)[0]; neck_w = span.max() - span.min(); ncx = (span.max() + span.min()) / 2
    col = body[:, int(ncx) - 4:int(ncx) + 5]
    red = ((col[..., 0] > 140) & (col[..., 1] < 110) & (col[..., 3] > 150)).mean(1) > 0.5
    ctop = int(np.nonzero(red & (np.arange(bH) > stub_top))[0][0])
    return ncx, stub_top, ctop, neck_w
for o, bi in {'b': 0, 'x': 1}.items():
    body0 = load(f'{K3}nug_outfit_{bi}.png')
    for ei, ex in enumerate(EXPR):
        head = load(f'{K3}nug_head_{ei}.png'); hm = M3[f'head_{ei}']; hH, hW = head.shape[:2]
        band = int(hm['band'])
        sp = np.nonzero(head[min(hH - 3, band + 8), :, 3] > 128)[0]           # head's own neck stub width
        hneck = (sp.max() - sp.min()) if len(sp) else 0.25 * hW
        head = head.copy(); head[band + 1:, :, 3] = 0                          # drop the head's neck stub
        _, _, _, nw0 = outfit_info(body0)
        body = resize(body0, 1.15 * hneck / nw0)
        ncx, stub_top, ctop, nw = outfit_info(body)
        bH, bW = body.shape[:2]
        # the neck inside the collar: plain shaded neck colour, no outline lines (it only peeks out in shadow)
        body = body.copy()
        yyb = np.arange(bH)[:, None]
        redb = (body[..., 0] > 140) & (body[..., 1] < 110) & (body[..., 2] < 110)
        xxb = np.arange(bW)[None, :]
        neckzone = (yyb < ctop + 2) & (np.abs(xxb - ncx) < nw / 2 + 8) & (body[..., 3] > 30) & ~ndi.binary_dilation(redb, iterations=1)
        body[..., 3] = np.where(neckzone, 0, body[..., 3])     # the head's chin sits on the rim: no separate neck needed
        CW, CH = 620, 660
        cv = np.zeros((CH, CW, 4), np.float32)
        by = CH - bH; bx = int(CW / 2 - ncx)
        hx = int(CW / 2 - hm['nx']); hy = int(by + ctop - band + 4)          # chin rests on the bandana / collar
        # measure the real gap under the nose and close it: chin overlaps the bandana / collar by 4 px
        hc = np.zeros((CH, CW, 4), np.float32); over(hc, head, hx, hy)
        bc = np.zeros((CH, CW, 4), np.float32); over(bc, body, bx, by)
        col = int(hx + hm['nx'])
        hbot = int(np.nonzero(hc[:, col - 3:col + 4, 3].min(1) > 200)[0].max())
        rb = (bc[:, col - 3:col + 4, 0] > 140) & (bc[:, col - 3:col + 4, 1] < 110) & (bc[:, col - 3:col + 4, 3] > 200)
        rtop = int(np.nonzero(rb.mean(1) > 0.5)[0].min())
        hy += (rtop + 4) - hbot
        # neck width just above the rim, then lower the head until its chin covers that width at the rim line
        nrow = rtop - 4
        orange = (bc[nrow, :, 3] > 200) & ~((bc[nrow, :, 0] > 140) & (bc[nrow, :, 1] < 110))
        xs = np.nonzero(orange)[0]; xs = xs[np.abs(xs - col) < 200]
        need = (xs.max() - xs.min()) * 1.06 if len(xs) else 0
        drop = 0
        for drop in range(0, 40):
            hc = np.zeros((CH, CW, 4), np.float32); over(hc, head, hx, hy + drop)
            sp = np.nonzero(hc[rtop - 1, :, 3] > 200)[0]; sp = sp[np.abs(sp - col) < 260]
            if len(sp) and (sp.max() - sp.min()) >= need: break
        hy += drop
        print(o, ex, 'neck width', int(need), 'head lowered', drop, 'px')
        over(cv, body, bx, by)
        over(cv, head, hx, hy)
        # muzzle width at mouth level for the mouth scale
        rowy = int(hm['nb'] + 0.3 * (hm['band'] - hm['nb'])); rr = head[rowy]
        cxs = np.nonzero((rr[:, 0] > 225) & (rr[:, 1] > 205) & (rr[:, 2] > 150) & (rr[:, 3] > 200))[0]
        cxs = cxs[np.abs(cxs - hm['nx']) < hW * 0.3]; muzzle_w = cxs.max() - cxs.min()
        ncx, nby = hx + hm['nx'], hy + hm['nb']
        for L, (m, mx, mb, mw) in zip(VIS, mouths):
            pw = np.nonzero((load(f'{K3}nug_mcell_{VIS.index(L)}.png')[..., 3] > 200).any(0))[0]
            s = 0.95 * muzzle_w / (pw.max() - pw.min()); mm = resize(m, s)
            fr = cv.copy(); over(fr, mm, int(round(ncx - mx * s)), int(round(nby - mb * s)))
            n = f'talk_nug3{o}_{ex}_{L}'; Image.fromarray(fr.clip(0, 255).astype(np.uint8)).save(K2 + n + '.png'); made.append(n)
        for d, L in zip('01234', 'XCDEB'):
            shutil.copy(f'{K2}talk_nug3{o}_{ex}_{L}.png', f'{K2}talk_nug3{o}_{ex}_{d}.png'); made.append(f'talk_nug3{o}_{ex}_{d}')
        shutil.copy(f'{K2}talk_nug3{o}_{ex}_X.png', f'{K2}talk_nug3{o}_{ex}_blink.png'); made.append(f'talk_nug3{o}_{ex}_blink')
for n in made:
    a = np.asarray(Image.open(K2 + n + '.png'))[..., 3] > 40; ys, xs = np.nonzero(a)
    meta[n] = {'w': a.shape[1], 'h': a.shape[0], 'bx': int(xs.min()), 'by': int(ys.min()), 'bw': int(xs.max()-xs.min()+1), 'bh': int(ys.max()-ys.min()+1)}
json.dump(meta, open('src/kit2.json', 'w'), indent=0)
print(len(made), 'frames')
