"""Talking ending drawing: put Paçoca's puppet mouths on a MOUTHLESS full-frame Canva drawing.
usage: python3 tools/end_mouths.py <drawing.png> <N> <name> <nose_x> <nose_top> <nose_bottom> <nose_width> [--chin=Y]
writes public/kit2/talk_pac3f<N>_<name>_<V>.png (whole 944x1680 frame, opaque) for every viseme.
Placement is kit_pac.py's: closed line = 2.2 x nose width, 0.55 nose-heights under the nose,
open mouths hang from the line (top at cy - 0.28 h), shrunk to keep a gap above the chin outline."""
import sys
import numpy as np
from PIL import Image
sys.path.insert(0, 'tools'); sys.path.insert(0, '.')
from kit_pac_lib import over, resize

VIS = 'ABCDEFGHX'
args = [a for a in sys.argv[1:] if not a.startswith('--')]
opt = dict(a[2:].split('=', 1) for a in sys.argv[1:] if a.startswith('--'))
src, N, name = args[0], int(args[1]), args[2]
nx, ntop, nbot, nw = map(float, args[3:7])

img = np.asarray(Image.open(src).convert('RGBA')).astype(np.float32)
mouths = {v: np.asarray(Image.open(f'public/kit3/pac_mouth_{v}.png').convert('RGBA')).astype(np.float32) for v in VIS}
lineA = mouths['A'].shape[1] - 6
sc = 2.2 * nw / lineA
cy = nbot + 0.55 * (nbot - ntop)
if 'chin' in opt:
    chin = int(opt['chin'])
else:
    col = img[:, int(nx), :3].max(1) < 70
    chin = int(cy) + 4 + int(np.argmax(col[int(cy) + 4:]))
print('scale', round(sc, 3), 'line y', round(cy, 1), 'chin', chin)
for v in VIS:
    ms = resize(mouths[v], sc)
    y = round(cy - ms.shape[0] / 2) if v in 'AX' else round(cy - ms.shape[0] * 0.28)
    room = chin - 8 - y
    if ms.shape[0] > room:
        ms = resize(mouths[v], sc * room / ms.shape[0]); y = round(cy - ms.shape[0] * 0.28)
    f = img.copy(); over(f, ms, round(nx - ms.shape[1] / 2), y)
    Image.fromarray(f.clip(0, 255).astype(np.uint8)).save(f'public/kit2/talk_pac3f{N}_{name}_{v}.png')
print('ok', N, name)
