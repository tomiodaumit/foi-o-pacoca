"""Paçoca layered puppet, step 2 (2026-12-13): heads on headless bodies.
Source: public/kit3/src/pacoca_bodies.png (Canva MAHdqvNsaGg): 0 sit, 1 sit paw-on-chest, 2 lying, 3 standing 3/4 right.
Scale/placement from the approved reference sheet (pacoca_ref.png, front sit): the bodies sheet is at the same
scale as the reference, so heads keep their size (nose width matched) and the chin sits CHIN_DY px below the
neck top edge (the head covers the neck opening). Run kit_pac.py first (it writes the head+mouth frames).
Out: public/kit2/talk_pac3f<p>_<expr>_<V>.png (p = pose index), out/pac_body_contact.png"""
import json, numpy as np
from PIL import Image
from scipy import ndimage as ndi
from kit3_cut import key, parts
from kit_pac_lib import over, resize

K2 = 'public/kit2/'; K3 = 'public/kit3/'
EXPR = ['neutral', 'happy', 'scared', 'suspicious', 'sad', 'determined', 'angry', 'shocked', 'smug', 'embarrassed', 'unimpressed', 'excited',
        'blink', 'look_left', 'look_right']
VIS = 'ABCDEFGHX'
REF_HEAD_W = 269      # head width (ear to ear) that matches the reference front-sit view (neutral head: nose 46 px = reference nose)
CHIN_DY = 75          # reference: chin is 300 px above the paws; on the sit body that is 75 px below the neck top
POSES = ['sit', 'chest', 'lie', 'stand', 'popcorn', 'secret', 'crossed']   # 4-6: Canva MAHdzffrSEI (pacoca_bodies2.png)
meta = json.load(open(K3 + 'pac_meta.json'))
bodies = parts(key('public/kit3/src/pacoca_bodies.png'), 4, rows=1)
# personality poses (2026-12-15: "Paçoca needs more personality"): popcorn lounge, secret lean, paws crossed.
# That sheet came out bigger (sitting 499 px vs 384): scale 0.77 to match
bodies += [resize(b, 0.77) for b in parts(key('public/kit3/src/pacoca_bodies2.png'), 3, rows=1)]
PAD_TOP = 260


def neck(b):
    """neck opening: top rows of the body; centre x of the topmost 25 px of the silhouette"""
    m = b[..., 3] > 128; ys = np.nonzero(m.any(1))[0]; t = ys.min()
    xs = np.nonzero(m[t:t + 25].any(0))[0]
    # if anything else reaches the top too (the tail: standing and popcorn poses), use the widest run = the neck
    # (user 2026-12-15: "Paçoca's head is not attached to the body" in the popcorn pose)
    row = m[t + 20]; nz = np.nonzero(row)[0]
    runs = np.split(nz, np.where(np.diff(nz) > 1)[0] + 1) if len(nz) else []
    if len(runs) > 1:
        xs = max(runs, key=len)
    return t, (xs.min() + xs.max()) / 2


def frame(pi, e, v):
    b = bodies[pi]; t, cx = neck(b)
    h = np.asarray(Image.open(f'{K2}talk_pac3h_{e}_{v}.png').convert('RGBA')).astype(np.float32)
    m = meta[e]; s = REF_HEAD_W / m['headw']   # every expression the same size on screen
    hs = resize(h, s); nx = m['nose'][0] * s; chin = m['chin'] * s
    H = b.shape[0] + PAD_TOP; W = b.shape[1] + 200
    f = np.zeros((H, W, 4), np.float32)
    over(f, b, 100, PAD_TOP)
    over(f, hs, round(100 + cx - nx), round(PAD_TOP + t + CHIN_DY - chin))
    return f


if __name__ == '__main__':
    import sys
    full = '--all' in sys.argv
    if full:
        for pi, p in enumerate(POSES):
            for e in EXPR:
                for v in VIS:
                    Image.fromarray(frame(pi, e, v).clip(0, 255).astype(np.uint8)).save(f'{K2}talk_pac3f{pi}_{e}_{v}.png')
    # contact: 4 poses x (neutral X, neutral D, happy C, angry B, shocked E) on light and dark backgrounds
    show = [('neutral', 'X'), ('neutral', 'D'), ('happy', 'C'), ('angry', 'B'), ('shocked', 'E')]
    cw, chh = 240, 300; tiles = []
    for pi in range(len(POSES)):
        for k, (e, v) in enumerate(show):
            im = Image.fromarray(frame(pi, e, v).clip(0, 255).astype(np.uint8)); im.thumbnail((cw - 10, chh - 10), Image.LANCZOS)
            bg = Image.new('RGBA', (cw, chh), (245, 225, 190, 255) if k % 2 == 0 else (60, 50, 70, 255))
            bg.alpha_composite(im, ((cw - im.width) // 2, chh - im.height - 5)); tiles.append(bg)
    sheet = Image.new('RGBA', (cw * 5, chh * 4))
    for i, tl in enumerate(tiles): sheet.paste(tl, ((i % 5) * cw, (i // 5) * chh))
    sheet.convert('RGB').save('out/pac_body_contact.png'); print('ok')
