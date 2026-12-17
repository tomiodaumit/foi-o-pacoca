"""Profile picture + channel banners for Foi o Paçoca, in the show's approved look
(green #1FA055 + yellow rays, Lilita One logo, smug Paçoca). usage: python3 tools/social.py
-> out/social/*.png"""
import cairocffi as cairo, cv2, numpy as np, os
OUT = 'out/social'; os.makedirs(OUT, exist_ok=True)
def _hex(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
BG, RAY, FILL, LINE = _hex('#1FA055'), _hex('#FFE066'), _hex('#FFD23F'), _hex('#123B23')
HEAD = 'public/kit2/talk_pac3h_smug_X.png'
BODY = 'public/kit2/talk_pac3f0_smug_X.png'
TAG = 'A culpa é sempre do cachorro.'


def canvas(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); cr = cairo.Context(s)
    cr.set_source_rgb(*BG); cr.paint(); return s, cr


def rays(cr, cx, cy, n=16, alpha=0.18, reach=4000, spread=0.12):
    cr.save(); cr.translate(cx, cy)
    for i in range(n):
        cr.rotate(6.2832 / n)
        if i % 2:
            cr.move_to(0, 0); cr.line_to(reach, -reach * spread); cr.line_to(reach, reach * spread); cr.close_path()
            cr.set_source_rgba(*RAY, alpha); cr.fill()
    cr.restore()


def text(cr, s, x, y, size, rgb, font='Lilita One', outline=None, shadow=None, anchor='c'):
    cr.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    cr.set_font_size(size); e = cr.text_extents(s)
    x0 = x - (e[2] / 2 + e[0]) if anchor == 'c' else x - e[0]
    if shadow:
        cr.move_to(x0, y + shadow); cr.text_path(s); cr.set_source_rgb(*LINE)
        if outline: cr.set_line_width(outline); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve()
        cr.fill()
    cr.move_to(x0, y); cr.text_path(s)
    if outline:
        cr.set_source_rgb(*LINE); cr.set_line_width(outline); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve()
    cr.set_source_rgb(*rgb); cr.fill(); return e


def width(cr, s, size, font='Lilita One'):
    cr.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    return cr.text_extents(s)[4]


def logo(cr, cx, y_base, size, stacked=False):
    """'FOI O PAÇOCA' in the title-card style; one line, or stacked like the cards"""
    sh, ol = size * 0.07, size * 0.15
    if stacked:
        text(cr, 'FOI O', cx, y_base - size * 0.9, size * 0.65, FILL, outline=ol * 0.87, shadow=sh)
        text(cr, 'PAÇOCA', cx, y_base, size, FILL, outline=ol, shadow=sh)
    else:
        text(cr, 'FOI O PAÇOCA', cx, y_base, size, FILL, outline=ol, shadow=sh)


def pill(cr, cx, cy, label, size):
    tw = width(cr, label, size, 'Montserrat'); w, h = tw + size * 1.6, size * 2.05
    x, y, r = cx - w / 2, cy - h / 2, h / 2
    cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -1.5708, 1.5708); cr.arc(x + r, y + r, r, 1.5708, 4.7124); cr.close_path()
    cr.set_source_rgb(*LINE); cr.fill()
    cr.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size)
    e = cr.text_extents(label); cr.move_to(cx - e[2] / 2 - e[0], cy - e[3] / 2 - e[1]); cr.text_path(label)
    cr.set_source_rgb(*FILL); cr.fill()


def paste(s, path, cx, cy, size, by_height=False):
    W, H = s.get_width(), s.get_height()
    im = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    ys, xs = np.nonzero(im[..., 3] > 20); im = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    k = size / (im.shape[0] if by_height else im.shape[1])
    im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    s.flush(); a = np.ndarray((H, W, 4), np.uint8, s.get_data())
    h, w = im.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    al = im[..., 3:4].astype(np.float32) / 255
    reg = a[y0:y0 + h, x0:x0 + w].astype(np.float32)
    reg[..., :3] = im[..., :3] * al + reg[..., :3] * (1 - al); reg[..., 3:4] = 255 * al + reg[..., 3:4] * (1 - al)
    a[y0:y0 + h, x0:x0 + w] = reg.astype(np.uint8); s.mark_dirty()


def save(s, name, jpg=False):
    W, H = s.get_width(), s.get_height(); s.flush()
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
    path = f'{OUT}/{name}'
    if jpg: cv2.imwrite(path, a[..., :3], [cv2.IMWRITE_JPEG_QUALITY, 95])
    else: cv2.imwrite(path, a[..., :3])
    print(path, W, H, os.path.getsize(path) // 1024, 'KB')


# 1. Profile picture, 1080x1080: the smug head alone, centred for a circle crop (IG, TikTok, YouTube, Facebook)
s, cr = canvas(1080, 1080)
rays(cr, 540, 560, alpha=0.20)
paste(s, HEAD, 540, 560, 760)
save(s, 'Foi o Pacoca - foto de perfil.png')

# 2. YouTube banner, 2560x1440; everything that matters inside the 1546x423 centre strip (y 508-931)
W, H = 2560, 1440
s, cr = canvas(W, H)
hx, cy = 1000, 720
rays(cr, hx, cy, n=20, alpha=0.18)
paste(s, HEAD, hx, cy + 4, 400)
logo(cr, 1560, 760, 168, stacked=True)
pill(cr, 1560, 855, TAG, 40)
save(s, 'Foi o Pacoca - banner YouTube.png')
# safe-area check copy (not for upload)
g = cv2.imread(f'{OUT}/Foi o Pacoca - banner YouTube.png')
cv2.rectangle(g, ((W - 1546) // 2, (H - 423) // 2), ((W + 1546) // 2, (H + 423) // 2), (0, 0, 255), 4)
cv2.rectangle(g, ((W - 2560) // 2, (H - 423) // 2), ((W + 2560) // 2, (H + 423) // 2), (255, 0, 0), 4)
cv2.imwrite('/tmp/yt_check.png', cv2.resize(g, None, fx=0.35, fy=0.35))

# 3. Facebook cover, 1640x624 (shows 820x312 on desktop; phones crop the sides, so keep it in the middle ~1100 px;
#    the round profile picture covers the lower-left corner on desktop, so nothing goes there)
W, H = 1640, 624
s, cr = canvas(W, H)
hx, cy = 560, 312
rays(cr, hx, cy, n=18, alpha=0.18)
paste(s, BODY, hx, cy + 10, 500, by_height=True)
logo(cr, 1040, 330, 150, stacked=True)
pill(cr, 1040, 420, TAG, 34)
save(s, 'Foi o Pacoca - capa Facebook.png')
g = cv2.imread(f'{OUT}/Foi o Pacoca - capa Facebook.png')
cv2.rectangle(g, ((W - 1110) // 2, 0), ((W + 1110) // 2, H), (0, 0, 255), 3)
cv2.imwrite('/tmp/fb_check.png', cv2.resize(g, None, fx=0.5, fy=0.5))
