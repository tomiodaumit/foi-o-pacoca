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
    return max(0, top - 4), min(f.shape[0], top + int(0.42 * H)), max(0, cx - w), min(f.shape[1], cx + w)


for i, (lab, f) in enumerate(zip(labels, figs)):
    pose_name, e = lab.split(':')
    if cf.get('head_thicken'): f = KC.thicken_lines(f, cf['head_thicken'])
    y0, y1, x0, x1 = head_box(f); h = f[y0:y1, x0:x1]
    nx, ntop, nbot, nw = KC.nose(h, cf.get('nose_pick', 'centre'), cf.get('nose_min', 60))
    sc = mouth_w * nw / lineA; cy = nbot + dy * (nbot - ntop); must = None
    if cf.get('mustache'):
        must, mb = KC.mustache(h, nbot, nx); cy = mb + dy * (nbot - ntop)
    col = (h[:, int(nx), :3].max(1) < 70) & (h[:, int(nx), 3] > 200)
    chin = int(cy) + 4 + int(np.argmax(col[int(cy) + 4:]))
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
