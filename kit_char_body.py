"""Human cast, step 2 (2026-12-14): heads on headless bodies (kit_char.py first).
Layers: whole body (its neck skin fills the collar V) -> head (neck stub's bottom outline cut off) -> the body's
collar band again, minus the body's neck and its outline, so the collar overlaps the head's neck: no seam line.
Scale/placement from the character's reference sheet (front view): ref head width and ref "head top -> shirt top"
distance, converted with the body sheet's scale (shirt top -> feet, standing pose vs reference).
usage: python3 kit_char_body.py mae [--all]
Out: public/kit2/talk_<c>3f<p>_<expr>_<V>.png (--all), out/<c>_body_contact.png"""
import json, sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from kit3_cut import key, parts
from kit_pac_lib import over, resize

K2 = 'public/kit2/'; K3 = 'public/kit3/'; S = 'public/kit3/src/'
EXPR = ['neutral', 'happy', 'scared', 'suspicious', 'sad', 'determined', 'angry', 'shocked', 'smug', 'embarrassed', 'unimpressed', 'excited']
VIS = 'ABCDEFGHX'
CHARS = {
    # bodies Canva MAHdq3n_z-w: 0 sit, 1 point, 2 hands on hips, 3 shrug; ref MAHdqs0KIgk
    'mae': dict(bodies='mae_bodies.png', ref='mae_ref.png', stand=2, shirt=lambda c: (c[..., 0] > 220) & (c[..., 1] > 150) & (c[..., 1] < 200) & (c[..., 2] < 120)),
}
PAD = 460


def skin(c):
    return (c[..., 0] > 200) & (c[..., 0] - c[..., 2] > 30) & (c[..., 1] > 150) & (c[..., 1] < 225)


def shirt_top(a, shirt, skip=0):
    m = a[..., 3] > 128; t = np.nonzero(m.any(1))[0].min()
    s = shirt(a[..., :3]) & m; s[:t + skip] = False
    rows = np.nonzero(s.sum(1) > 25)[0]          # a real band of shirt, not earrings or a scrunchie
    return rows.min(), t, np.nonzero(m.any(1))[0].max()


def setup(name):
    cf = CHARS[name]
    ref = parts(key(S + cf['ref']), 4, rows=1)[0]
    rs, rt, rb = shirt_top(ref, cf['shirt'], skip=200)          # skip the orange scrunchie
    rm = ref[..., 3] > 128
    ref_head_w = max((np.nonzero(rm[y])[0].max() - np.nonzero(rm[y])[0].min()) for y in range(rt, rs - 40) if rm[y].any())
    bodies = parts(key(S + cf['bodies']), 4, rows=1)
    bs, bt, bb = shirt_top(bodies[cf['stand']], cf['shirt'])
    k = (bb - bs) / (rb - rs)                                   # body sheet px per reference px
    clean = []
    for b in bodies:
        b = b.copy(); s, t, _ = shirt_top(b, cf['shirt'])
        # the body's own neck: skin connected to the top, within the collar area
        top = np.zeros(b.shape[:2], bool); top[:s + 45] = True
        sk = skin(b[..., :3]) & (b[..., 3] > 128) & top
        lab, n = ndi.label(sk)
        neck = np.zeros_like(sk)
        for i in range(1, n + 1):
            ys, xs = np.nonzero(lab == i)
            if ys.min() <= s + 6 and len(ys) > 30: neck |= lab == i
        # its outline: dark pixels touching the neck, above the shirt top + a few px
        dark = (b[..., :3].max(2) < 80) & (b[..., 3] > 128)
        ring = ndi.binary_dilation(neck, iterations=8) & dark; ring[s + 4:] = False
        # layers: base = whole body (its neck skin fills the collar V); collar = the top band of the body
        # WITHOUT its neck and the neck's outline, drawn again over the head
        collar = b.copy(); band = np.zeros(b.shape[:2], bool); band[:s + 60] = True
        # back of the collar (the opening seen from the front): regions enclosed by outline whose top is at the
        # very top of the body; they and their outline go BEHIND the head's neck, only the front flaps go on top
        enc = ndi.binary_fill_holes(dark | ~(b[..., 3] > 128)) & ~dark & band
        lab2, n2 = ndi.label(enc); back = np.zeros_like(enc)
        for i in range(1, n2 + 1):
            ys, xs = np.nonzero(lab2 == i)
            if ys.min() <= t + 12 and not (lab2 == i)[s + 50:].any(): back |= lab2 == i
        back = ndi.binary_dilation(back, iterations=8) & band
        collar[~band | neck | ring | back, 3] = 0
        clean.append((b, s, collar))
    return dict(k=k, ref_head_w=ref_head_w, head_to_shirt=(rs - rt), bodies=clean)


def frame(name, st, meta, pi, e, v):
    b, s, collar = st['bodies'][pi]
    h = np.asarray(Image.open(f'{K2}talk_{name}3h_{e}_{v}.png').convert('RGBA')).astype(np.float32)
    sc = st['k'] * st['ref_head_w'] / meta[e]['headw']
    hs = resize(h, sc)
    hb = np.nonzero((hs[..., 3] > 128).any(1))[0].max(); hs[hb - round(9 * sc):, :, 3] = 0   # drop the neck stub's bottom outline
    hm = hs[..., 3] > 128; hx = np.nonzero(hm.any(0))[0]; htop = np.nonzero(hm.any(1))[0].min()
    # head centre over the collar centre
    bm = b[..., 3] > 128; row = np.nonzero(bm[s + 3])[0]; cx = (row.min() + row.max()) / 2 if len(row) else b.shape[1] / 2
    H = b.shape[0] + PAD; W = b.shape[1] + 200
    f = np.zeros((H, W, 4), np.float32)
    hx_c = (hx.min() + hx.max()) / 2
    over(f, b, 100, PAD)
    over(f, hs, round(100 + cx - hx_c), round(PAD + s - st['k'] * st['head_to_shirt'] - htop))
    over(f, collar, 100, PAD)
    return f


if __name__ == '__main__':
    name = sys.argv[1]
    meta = json.load(open(f'{K3}{name}_meta.json')); st = setup(name)
    print('scale k', round(st['k'], 3), 'ref head w', st['ref_head_w'])
    if '--all' in sys.argv:
        for pi in range(4):
            for e in EXPR:
                for v in VIS:
                    Image.fromarray(frame(name, st, meta, pi, e, v).clip(0, 255).astype(np.uint8)).save(f'{K2}talk_{name}3f{pi}_{e}_{v}.png')
    show = [('neutral', 'X'), ('neutral', 'D'), ('happy', 'C'), ('angry', 'B'), ('shocked', 'E')]
    cw, ch = 260, 420; sheet = Image.new('RGBA', (cw * 5, ch * 4))
    for pi in range(4):
        for k, (e, v) in enumerate(show):
            im = Image.fromarray(frame(name, st, meta, pi, e, v).clip(0, 255).astype(np.uint8)); im = im.crop(im.getbbox()); im.thumbnail((cw - 10, ch - 10), Image.LANCZOS)
            bg = Image.new('RGBA', (cw, ch), (245, 225, 190, 255) if k % 2 == 0 else (60, 50, 70, 255))
            bg.alpha_composite(im, ((cw - im.width) // 2, ch - im.height - 5)); sheet.paste(bg, (k * cw, pi * ch))
    sheet.convert('RGB').save(f'out/{name}_body_contact.png'); print('ok')
