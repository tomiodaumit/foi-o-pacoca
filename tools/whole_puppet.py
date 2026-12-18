"""Whole-character puppets (user 2026-12-16: "create Marcão's head attached to his shirt in Canva and just move his
mouth"): each drawing is the WHOLE character (head + body drawn together by Canva, mouthless); only the mouth is added,
with the same nose-based placement as the head kit (kit_char.py), so there is no head/body join at all.

usage: python3 tools/whole_puppet.py <char> <sheet.png> <n> <name>:<expr>,<name>:<expr>,... [--mouth-w X] [--strict]
  <char>    kit_char config to borrow mouths / mouth_dy / mustache from (marcao, mae)
  writes    public/kit2/talk_<char>w3f<i>_<expr>_<V>.png  (pose i = order in the sheet), plus a blink frame per drawing
            (expr 'blink', made by tools/derive_eyes-style lid fill) and out/<char>w_contact.png
"""
import sys, os, json
sys.path.insert(0, os.getcwd())
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
import kit_char as KC
from kit3_cut import parts, key
from kit_pac_lib import key_strict

args = [a for a in sys.argv[1:] if not a.startswith('--')]
char, sheet, n, labels = args[0], args[1], int(args[2]), args[3].split(',')
opt = {a.split('=')[0]: a.split('=')[1] if '=' in a else True for a in sys.argv[1:] if a.startswith('--')}
cf = KC.CHARS[char]
mouth_w = float(opt.get('--mouth-w', cf['mouth_w']))
off = int(opt.get('--offset', 0))
dy = float(opt.get('--mouth-dy', cf['mouth_dy']))
figs = parts((key_strict if opt.get('--strict') else key)(sheet), n, rows=1)
assert len(figs) == n == len(labels), (len(figs), n, len(labels))
mouths = [KC.mouth_ink(c, cf['patch_erode']) for c in parts(key(KC.S + cf['mouths']), 9, rows=3)]
lineA = mouths[0].shape[1] - 6
name = char + 'w'
rows = []


def head_box(f):
    """the head: from the top of the hair down to the collar; columns of the widest run around the hair's centre"""
    a = f[..., 3] > 128; ys = np.nonzero(a.any(1))[0]; top, bot = ys.min(), ys.max(); H = bot - top
    # centre column of the head = middle of the run of pixels 6% below the top that contains the hair's darkest mass
    hair_row = top + int(0.06 * H); xs = np.nonzero(a[hair_row])[0]
    runs = np.split(xs, np.nonzero(np.diff(xs) > 2)[0] + 1); run = max(runs, key=len); cx = int(run.mean())
    w = int(0.30 * H) if H > 0 else 100
    return max(0, top - 4), min(f.shape[0], top + int(float(opt.get('--head-frac', cf.get('head_frac', 0.42))) * H)), max(0, cx - w), min(f.shape[1], cx + w)


for i, (lab, f) in enumerate(zip(labels, figs)):
    pose_name, e = lab.split(':')
    if cf.get('head_thicken'): f = KC.thicken_lines(f, cf['head_thicken'])
    if cf.get('stubble'):
        # Jurandir: Canva drew a faint smile inside his grey stubble; find the stubble patch, paint the smile out, and
        # put the talking mouth in the stubble (no nose search: his nose outline is open)
        import cv2
        Hf = f.shape[0]; up = f[:int(0.40 * Hf)]; c = up[..., :3]
        grey = (c.max(2) - c.min(2) < 60) & (c.max(2) > 95) & (c.max(2) < 190) & (up[..., 3] > 200)
        lab, k = ndi.label(ndi.binary_closing(grey, iterations=3)); sz = ndi.sum(np.ones_like(lab), lab, range(1, k + 1))
        j = int(np.argmax(sz)) + 1; st = ndi.binary_fill_holes(lab == j)
        ys, xs = np.nonzero(st); sy0, sy1, sx0, sx1 = ys.min(), ys.max(), xs.min(), xs.max()
        inner = ndi.binary_erosion(st, iterations=5)
        ink = inner & (c.max(2) < 120) & ~grey
        ink = ndi.binary_dilation(ink, iterations=2) & inner
        img = cv2.cvtColor(f[..., :3].clip(0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR)
        m8 = np.zeros(img.shape[:2], np.uint8); m8[:up.shape[0]][ink] = 255
        img = cv2.inpaint(img, m8, 5, cv2.INPAINT_TELEA)
        f = f.copy(); f[..., :3] = cv2.cvtColor(img, cv2.COLOR_BGR2RGB).astype(f.dtype)
        y0, y1, x0, x1 = 0, f.shape[0], 0, f.shape[1]; h = f
        nx = (sx0 + sx1) / 2; nw = (sx1 - sx0) * 0.36; ntop, nbot = sy0 - 20, sy0
        sc = mouth_w * nw / lineA; cy = sy0 + dy * (sy1 - sy0); must = None; chin = sy1 + 4
    elif cf.get('mustache_grey'):
        # Seu Biscoito (nº 11): grey moustache, hat over the hair; the moustache is the widest flat grey blob in the
        # top 45% of the figure. The mouth goes under it, centred on it, sized from its width.
        Hf = f.shape[0]; up = f[:int(0.45 * Hf)]; c = up[..., :3]
        grey = (c.max(2) - c.min(2) < 25) & (c.max(2) > 60) & (c.max(2) < 150) & (up[..., 3] > 200)
        lab, k = ndi.label(ndi.binary_opening(grey, iterations=2)); best = None
        for j in range(1, k + 1):
            ys, xs = np.nonzero(lab == j)
            if len(ys) < 150: continue
            wd, ht = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
            score = wd / ht * len(ys) ** 0.5
            if wd > 1.6 * ht and (best is None or score > best[0]): best = (score, j)
        assert best, 'moustache not found'
        m = lab == best[1]; ys, xs = np.nonzero(m)
        y0, y1, x0, x1 = 0, f.shape[0], 0, f.shape[1]; h = f
        must = ndi.binary_dilation(m, iterations=3) & (f[..., 3] > 0) if False else None
        mw = xs.max() - xs.min(); nx = (xs.min() + xs.max()) / 2; nw = 0.42 * mw
        ntop, nbot = ys.min(), ys.max(); mb = ys.max()
        sc = mouth_w * nw / lineA; cy = mb + dy * (nbot - ntop)
        mk = np.zeros(f.shape[:2], bool); mk[:up.shape[0]] = ndi.binary_dilation(m, iterations=3)
        must = mk & (f[..., 3] > 0)
        col = (f[:, int(nx), :3].max(1) < 70) & (f[:, int(nx), 3] > 200)
        chin = int(cy) + 4 + int(np.argmax(col[int(cy) + 4:]))
    else:
      y0, y1, x0, x1 = head_box(f)
      # --nose<i>=x,top,bottom,width (sheet-figure coords) gives a nose by hand: an open profile nose, or a chain loop
      # that the finder takes for the nose (Davi, Ep. 9); otherwise a turned head's nose may sit off the hair's centre,
      # so the box slides until the nose is found
      for sh in ([] if f'--nose{i}' in opt else [0, 20, -20, 40, -40, 60, -60]) + ['manual']:
          if sh == 'manual':
              nx, ntop, nbot, nw = [int(v) for v in opt[f'--nose{i}'].split(',')]; nx -= x0; h = f[y0:y1, x0:x1]; break
          a0, a1 = max(0, x0 + sh), min(f.shape[1], x1 + sh); h = f[y0:y1, a0:a1]
          try:
              nx, ntop, nbot, nw = KC.nose(h, opt.get('--nose-pick', cf.get('nose_pick', 'centre')), int(opt.get('--nose-min', cf.get('nose_min', 60))), cf.get('nose_close', 0)); x0, x1 = a0, a1; break
          except AssertionError:
              if sh == -60 and f'--nose{i}' not in opt: raise
      sc = mouth_w * nw / lineA; cy = nbot + dy * (nbot - ntop); must = None
      if cf.get('mustache'):
          must, mb = KC.mustache(h, nbot, nx, cf.get('mustache_grey', False)); cy = mb + dy * (nbot - ntop)
      col = (h[:, int(nx), :3].max(1) < 70) & (h[:, int(nx), 3] > 200)
      run = int(opt.get('--chin-run', 1))   # --chin-run=N: the jaw line is N+ dark px in a row (stubble dots are not)
      cr = np.convolve(col[int(cy) + 4:].astype(int), np.ones(run, int), 'full')[run - 1:] >= run if run > 1 else col[int(cy) + 4:]
      chin = int(cy) + 4 + int(np.argmax(cr))
    row = []
    for v, m in zip(KC.VIS, mouths):
        ms = KC.resize(m, sc)
        y = round(cy - ms.shape[0] / 2) if v in 'AX' else round(cy - ms.shape[0] * 0.28)
        room = chin - 6 - y
        if ms.shape[0] > room:
            ms = KC.resize(m, sc * room / ms.shape[0]); y = round(cy - ms.shape[0] * 0.28)
        ms = KC.thicken(ms, cf.get('thicken', 0))
        hh = h.copy(); KC.over(hh, ms, round(nx - ms.shape[1] / 2), y)
        if must is not None: hh[must] = h[must]                 # moustache in front of the mouth
        out = f.copy(); out[y0:y1, x0:x1] = hh
        Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(f'public/kit2/talk_{name}3f{i + off}_{e}_{v}.png')
        row.append(out)
    rows.append(row)
    print(i, pose_name, e, 'nose', (round(float(nx)) + x0, int(ntop) + y0), 'mouth scale', round(float(sc), 3))

cw = 220; sheet_img = Image.new('RGBA', (cw * 5, cw * len(rows)))
for r, row in enumerate(rows):
    for k, fr in enumerate([row[j] for j in (0, 1, 2, 3, 8)]):
        im = Image.fromarray(fr.clip(0, 255).astype(np.uint8)); im.thumbnail((cw, cw), Image.LANCZOS)
        bg = Image.new('RGBA', (cw, cw), (128, 128, 128, 255)); bg.alpha_composite(im, ((cw - im.width) // 2, (cw - im.height) // 2))
        sheet_img.paste(bg, (k * cw, r * cw))
sheet_img.convert('RGB').save(f'out/{name}_contact_{off}.png'); print('ok', name)
