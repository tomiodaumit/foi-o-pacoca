"""Title card, end card and name tags for Foi o Paçoca (1080x1920), drawn with cairo.
usage: python3 tools/cards.py   -> public/kit3/cards/*.png"""
import cairocffi as cairo, cv2, numpy as np, os
W, H = 1080, 1920
OUT = 'public/kit3/cards'; os.makedirs(OUT, exist_ok=True)
YEL, DARK, CREAM = (1.0, 0.82, 0.25), (0.23, 0.13, 0.07), (1.0, 0.97, 0.9)


def surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); return s, cairo.Context(s)


def save(s, name):
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()   # BGRA premultiplied
    al = a[..., 3:4].astype(np.float32) / 255
    rgb = np.where(al > 0, a[..., :3] / np.maximum(al, 1e-6), 0).clip(0, 255).astype(np.uint8)
    cv2.imwrite(f'{OUT}/{name}', np.dstack([rgb, a[..., 3]]))


FONT = ['Lilita One']   # user pick 2026-12-14 (public/fonts/LilitaOne-Regular.ttf; copy it to ~/.fonts)
def _hex(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
# 'Green + yellow' (user pick 2026-12-14)
PAL = dict(bg=_hex('#1FA055'), ray=_hex('#FFE066'), ray_a=0.18, fill=_hex('#FFD23F'), line=_hex('#123B23'), pill=_hex('#123B23'), pill_text=_hex('#FFD23F'))   # display font for the logo words; body text stays Montserrat


def text(cr, s, x, y, size, rgb, anchor='c', outline=None, font=None, shadow=None):
    cr.select_font_face(font or 'Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    cr.set_font_size(size); e = cr.text_extents(s)
    x0 = x - (e[2] / 2 + e[0]) if anchor == 'c' else x - e[0]
    if shadow:                               # hard offset shadow (dx, dy, rgb)
        cr.move_to(x0 + shadow[0], y + shadow[1]); cr.text_path(s)
        if outline:
            cr.set_source_rgb(*shadow[2]); cr.set_line_width(outline[0]); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve()
        cr.set_source_rgb(*shadow[2]); cr.fill()
    cr.move_to(x0, y); cr.text_path(s)
    if outline:
        cr.set_source_rgb(*outline[1]); cr.set_line_width(outline[0]); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve()
    cr.set_source_rgb(*rgb); cr.fill()
    return e


def rrect(cr, x, y, w, h, r):
    cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -1.5708, 0); cr.arc(x + w - r, y + h - r, r, 0, 1.5708)
    cr.arc(x + r, y + h - r, r, 1.5708, 3.1416); cr.arc(x + r, y + r, r, 3.1416, 4.7124); cr.close_path()


def paste_head(s, path, cx, cy, size, by_height=False):
    """paste a puppet png (BGRA) centred at (cx, cy), scaled to `size` px wide (or tall, by_height)"""
    hd = cv2.imread(path, cv2.IMREAD_UNCHANGED)
    ys, xs = np.nonzero(hd[..., 3] > 20); hd = hd[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    k = size / (hd.shape[0] if by_height else hd.shape[1]); hd = cv2.resize(hd, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    a = np.ndarray((H, W, 4), np.uint8, s.get_data())
    h, w = hd.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    al = hd[..., 3:4].astype(np.float32) / 255
    reg = a[y0:y0 + h, x0:x0 + w].astype(np.float32)
    reg[..., :3] = hd[..., :3] * al + reg[..., :3] * (1 - al); reg[..., 3:4] = 255 * al + reg[..., 3:4] * (1 - al)
    a[y0:y0 + h, x0:x0 + w] = reg.astype(np.uint8); s.mark_dirty()


def card(name, head, line2, line3=None, body=False):
    s, cr = surface()
    cr.set_source_rgb(*PAL['bg']); cr.paint()
    # soft rays behind the head
    cr.save(); cr.translate(W / 2, 860)
    for i in range(16):
        cr.rotate(6.2832 / 16); cr.move_to(0, 0); cr.line_to(1400, -170); cr.line_to(1400, 170); cr.close_path()
        cr.set_source_rgba(*PAL['ray'], PAL['ray_a'] if i % 2 else 0.0); cr.fill()
    cr.restore()
    if body:                                  # whole sitting Paçoca, feet just above the logo
        paste_head(s, head, W / 2, 720, 840, by_height=True)
    else:
        paste_head(s, head, W / 2, 820, 600)
    f = FONT[0]; sh = (0, 14, PAL['line'])
    text(cr, 'FOI O', W / 2, 1300, 130, PAL['fill'], outline=(26, PAL['line']), font=f, shadow=sh)
    text(cr, 'PAÇOCA', W / 2, 1480, 200, PAL['fill'], outline=(30, PAL['line']), font=f, shadow=sh)
    rrect(cr, 150, 1570, W - 300, 130, 65); cr.set_source_rgb(*PAL['pill']); cr.fill()
    text(cr, line2, W / 2, 1658, 62, PAL['pill_text'])
    if line3: text(cr, line3, W / 2, 1790, 46, DARK)
    save(s, name)


def tag(name, who, line):
    """name tag (lower third, above the Shorts/Reels UI zone), transparent around it"""
    s, cr = surface()
    cr.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    cr.select_font_face(FONT[0], cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(66); w1 = cr.text_extents(who)[4]
    cr.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    cr.set_font_size(40); w2 = cr.text_extents(line)[4]
    x, y = 70, 1330
    rrect(cr, x, y, w1 + 70, 96, 18); cr.set_source_rgb(*PAL['fill']); cr.fill()
    rrect(cr, x + 18, y + 96, w2 + 56, 70, 14); cr.set_source_rgb(*PAL['line']); cr.fill()
    text(cr, who, x + 35, y + 74, 66, PAL['line'], anchor='l', font=FONT[0])
    text(cr, line, x + 46, y + 145, 40, PAL['fill'], anchor='l')
    save(s, name)


def bug(name):
    """small 'FOI O PAÇOCA' logo for the top of every frame, clear of the Shorts/Reels top icons"""
    s, cr = surface()
    # user 2026-12-14: "make the watermark less obvious" -> small, plain white, 35% opacity, no outline/shadow
    text(cr, 'FOI O PAÇOCA', W / 2, 190, 40, (1, 1, 1), font=FONT[0])
    a = np.ndarray((H, W, 4), np.uint8, s.get_data()); a[:] = (a.astype(np.float32) * 0.35).astype(np.uint8); s.mark_dirty()
    save(s, name)


if __name__ == '__main__':
    bug('bug.png')
    card('title_ep1.png', 'public/kit2/talk_pac3f0_smug_X.png', 'O Pudim Sumiu', body=True)
    card('end.png', 'public/kit2/talk_pac3h_smug_X.png', 'Segue pro próximo!')
    # name tags are not used (user 2026-12-14: "I don't want these for any video")
    print('ok')
