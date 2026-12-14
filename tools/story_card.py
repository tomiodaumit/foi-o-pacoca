"""Ep. 1 "A Marmita da Bia": full-frame Instagram-story close-ups (1080x1920), drawn with cairo.
Larissa's story: Bia's strogonoff in the pot labelled "BIA. NÃO MEXE." + caption "o boy cozinhou pra mim".
reply=True adds Bia's typed reply in the message bar. Fictional app look (no real logos).
usage: python3 tools/story_card.py  -> public/kit3/cards/story_marmita.png, story_marmita_reply.png"""
import math, cairocffi as cairo, cv2, numpy as np

W, H = 1080, 1920
OUT = 'public/kit3/cards/'
SANS = 'DejaVu Sans'


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def text(c, s, x, y, size, rgb=(1, 1, 1), bold=True, center=False):
    c.select_font_face(SANS, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); c.set_source_rgb(*rgb)
    if center:
        e = c.text_extents(s); x -= e[2] / 2 + e[0]
    c.move_to(x, y); c.show_text(s)


def wrap(c, s, size, maxw):
    c.set_font_size(size); words, lines, cur = s.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if c.text_extents(t)[2] > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    return lines + [cur]


def heart(c, x, y, s, rgb):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(0, 0.35)
    c.curve_to(-1.0, -0.35, -0.5, -1.0, 0, -0.45); c.curve_to(0.5, -1.0, 1.0, -0.35, 0, 0.35)
    c.set_source_rgb(*rgb); c.fill(); c.restore()


def card(reply):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    # background: the kitchen set, blurred and darkened (the phone fills the frame)
    bg = cv2.imread('public/kit3/src/set_kitchen.png'); bg = cv2.resize(bg, (W, H)); bg = cv2.GaussianBlur(bg, (0, 0), 18)
    bg = (bg * 0.45).astype(np.uint8)
    rgba = np.dstack([bg, np.full(bg.shape[:2], 255, np.uint8)])
    img = cairo.ImageSurface.create_for_data(bytearray(rgba.tobytes()), cairo.FORMAT_ARGB32, W, H)
    c.set_source_surface(img, 0, 0); c.paint()
    # phone
    PX, PY, PW, PH = 110, 70, 860, 1780
    rrect(c, PX, PY, PW, PH, 90); c.set_source_rgb(0.06, 0.06, 0.07); c.fill()
    SX, SY, SW, SH = PX + 22, PY + 22, PW - 44, PH - 44
    rrect(c, SX, SY, SW, SH, 70); c.save(); c.clip()
    g = cairo.LinearGradient(0, SY, 0, SY + SH); g.add_color_stop_rgb(0, 0.93, 0.80, 0.55); g.add_color_stop_rgb(1, 0.85, 0.62, 0.40)
    c.set_source(g); c.paint()
    # story progress bars + header
    for i in range(3):
        rrect(c, SX + 40 + i * 255, SY + 60, 235, 8, 4); c.set_source_rgba(1, 1, 1, 0.95 if i < 2 else 0.45); c.fill()
    c.arc(SX + 90, SY + 140, 38, 0, 2 * math.pi); c.set_source_rgb(0.93, 0.35, 0.55); c.fill()
    c.arc(SX + 90, SY + 140, 30, 0, 2 * math.pi); c.set_source_rgb(0.98, 0.85, 0.75); c.fill()
    text(c, 'larissa.m', SX + 145, SY + 152, 38); nw = c.text_extents('larissa.m')[4]
    text(c, '3:31', SX + 165 + nw, SY + 152, 34, (1, 1, 1), bold=False)
    # the photo: a table top, the plastic pot of strogonoff with the masking-tape label, a fork
    cx, cy = SX + SW / 2, SY + 900
    c.rectangle(SX, SY + 520, SW, 880); c.set_source_rgb(0.55, 0.36, 0.22); c.fill()        # wooden table
    for k in range(6):
        c.move_to(SX, SY + 560 + k * 140); c.line_to(SX + SW, SY + 590 + k * 140)
        c.set_source_rgba(0.35, 0.22, 0.12, 0.5); c.set_line_width(4); c.stroke()
    rrect(c, cx - 300, cy - 120, 600, 380, 50); c.set_source_rgba(0.95, 0.97, 1.0, 0.92); c.fill_preserve()   # pot body
    c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(7); c.stroke()
    c.save(); c.translate(cx, cy - 115); c.scale(300, 70); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()      # food surface
    c.set_source_rgb(0.62, 0.38, 0.18); c.fill_preserve(); c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(7); c.stroke()
    for (dx, dy, r) in [(-140, -10, 34), (-40, 15, 28), (70, -20, 36), (170, 10, 26), (10, -40, 22), (-200, 20, 20)]:
        c.arc(cx + dx, cy - 115 + dy * 0.6, r, 0, 2 * math.pi); c.set_source_rgb(0.80, 0.55, 0.30); c.fill()    # mushrooms
    c.set_source_rgba(1, 0.97, 0.9, 0.85); c.set_line_width(9)
    c.move_to(cx - 180, cy - 115); c.curve_to(cx - 80, cy - 160, cx + 40, cy - 70, cx + 160, cy - 125); c.stroke()  # cream swirl
    # masking-tape label
    c.save(); c.translate(cx, cy + 90); c.rotate(-0.05)
    c.rectangle(-270, -60, 540, 120); c.set_source_rgb(0.96, 0.92, 0.78); c.fill()
    text(c, 'BIA. NÃO MEXE.', 0, 22, 60, (0.08, 0.08, 0.12), center=True)
    c.restore()
    # fork leaning on the pot
    c.save(); c.translate(cx + 330, cy - 40); c.rotate(0.5)
    c.set_source_rgb(0.78, 0.80, 0.84); c.rectangle(-9, 0, 18, 300); c.fill()
    for k in range(4): c.rectangle(-26 + k * 15, -90, 8, 95); c.fill()
    c.rectangle(-26, -5, 53, 16); c.fill(); c.restore()
    # caption sticker
    cap = 'o boy cozinhou pra mim'
    c.select_font_face(SANS, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(44)
    tw = c.text_extents(cap)[2]
    bw = tw + 130; bx = cx - bw / 2
    rrect(c, bx, SY + 330, bw, 100, 26); c.set_source_rgb(1, 1, 1); c.fill()
    text(c, cap, bx + 35, SY + 396, 44, (0.1, 0.1, 0.1))
    heart(c, bx + bw - 55, SY + 382, 30, (0.93, 0.2, 0.35))
    # message bar
    MY = SY + SH - 200
    if reply:
        lines = wrap(c, 'Que bom que gostou. Da próxima vez ele te leva pra jantar com o dinheiro dele.', 40, SW - 200)
        bh = 60 + 52 * len(lines)
        rrect(c, SX + 60, MY + 80 - bh, SW - 120, bh, 40); c.set_source_rgb(0.98, 0.98, 0.98); c.fill()
        for i, ln in enumerate(lines):
            text(c, ln, SX + 100, MY + 80 - bh + 70 + i * 52, 40, (0.1, 0.1, 0.1), bold=False)
        text(c, 'Enviada', SX + SW - 100, MY + 125, 30, (1, 1, 1), center=True)
    else:
        rrect(c, SX + 60, MY, SW - 120, 90, 45); c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(4); c.stroke()
        text(c, 'Enviar mensagem', SX + 110, MY + 58, 36, (1, 1, 1), bold=False)
    c.restore()
    return s


for reply, name in [(False, 'story_marmita.png'), (True, 'story_marmita_reply.png')]:
    card(reply).write_to_png(OUT + name); print('wrote', OUT + name)
