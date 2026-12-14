import numpy as np
from PIL import Image


def over(dst, src, x, y):
    h, w = src.shape[:2]; H, W = dst.shape[:2]
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    s = src[y0-y:y1-y, x0-x:x1-x]; d = dst[y0:y1, x0:x1]
    sa = s[..., 3:4] / 255; da = d[..., 3:4] / 255; oa = sa + da * (1 - sa)
    d[..., :3] = np.where(oa > 0, (s[..., :3] * sa + d[..., :3] * da * (1 - sa)) / np.maximum(oa, 1e-6), 0); d[..., 3:4] = oa * 255


def resize(a, s):
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    return np.asarray(im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)).astype(np.float32)




def key_strict(path, bg=(9, 247, 16)):
    """green key for characters who WEAR green (Pai Marcão's t-shirt): only colours close to the bright #00FF00
    screen become transparent; despill only on the soft edge, so a dark-green shirt keeps its colour."""
    a = np.asarray(Image.open(path).convert('RGB')).astype(np.float32)
    d = np.sqrt(((a - np.array(bg, np.float32)) ** 2).sum(2))
    alpha = np.clip((d - 70) / 70, 0, 1)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    edge = alpha < 0.98
    g = np.where(edge, np.minimum(g, np.maximum(r, b) + 10), g)
    return np.dstack([r, g, b, alpha * 255])
