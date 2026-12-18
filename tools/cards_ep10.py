"""Posting nº 10 "O Celular do Davi": close-ups (1080x1920).
  video_ep10.png  - N04: Nonato's phone video of Davi singing to the lamp post (MAHeFgaDTY4) with a REC overlay
  calls_ep10.png  - D09: lock screen, 14 chamadas perdidas, Mãe
  pix_ep10.png    - D09: Pix enviado R$ 50,00 para Nonato, 04:10
usage: python3 tools/cards_ep10.py"""
import math, cairocffi as cairo, cv2, numpy as np
src = open('tools/cards_ep8.py').read().split("\nfor name, f in")[0]
ns = {}; exec(src, ns)
W, H, rrect, text, phone = ns['W'], ns['H'], ns['rrect'], ns['text'], ns['phone']
OUT = 'public/kit3/cards/'
SET = 'public/kit3/src/set_corner.png'


def surf_from(bgr):
    rgba = np.dstack([bgr, np.full(bgr.shape[:2], 255, np.uint8)])
    return cairo.ImageSurface.create_for_data(bytearray(rgba.tobytes()), cairo.FORMAT_ARGB32, W, H)


def backdrop(c, dim=0.45):
    bg = cv2.resize(cv2.imread(SET), (W, H)); bg = (cv2.GaussianBlur(bg, (0, 0), 18) * dim).astype(np.uint8)
    c.set_source_surface(surf_from(bg), 0, 0); c.paint()


def video():
    im = cv2.imread('public/kit3/src/scene_davi_lamppost.png')[330:330 + 800, 0:450]   # the phone is pointed at Davi and the lamp
    im = cv2.resize(im, (W, H), interpolation=cv2.INTER_CUBIC)
    im = cv2.addWeighted(im, 0.92, np.full_like(im, 20), 0.08, 0)          # a little washed out, like a phone video
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_surface(surf_from(im), 0, 0); c.paint()
    c.arc(90, 110, 22, 0, 2 * math.pi); c.set_source_rgb(0.9, 0.1, 0.1); c.fill()
    text(c, 'REC', 128, 128, 52, (1, 1, 1), True)
    c.select_font_face('Montserrat', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(52)
    e = c.text_extents('04:02'); c.move_to(W - 70 - e[4], 128); c.set_source_rgb(1, 1, 1); c.show_text('04:02')
    c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(6)                    # viewfinder corners
    for x, y, dx, dy in [(50, 200, 1, 1), (W - 50, 200, -1, 1), (50, H - 60, 1, -1), (W - 50, H - 60, -1, -1)]:
        c.move_to(x, y + dy * 90); c.line_to(x, y); c.line_to(x + dx * 90, y); c.stroke()
    return s


def calls():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    SX, SY, SW, SH = phone(c, (0.12, 0.14, 0.22))
    cx = SX + SW / 2
    text(c, '09:47', cx, SY + 260, 150, (1, 1, 1), True, True)
    text(c, 'sábado', cx, SY + 340, 40, (0.85, 0.85, 0.9), False, True)
    for i, (t, sub) in enumerate([('Mãe', '14 chamadas perdidas'), ('Mãe', 'Mensagem de voz (3)'), ('Banco', 'Pix enviado: R$ 50,00')]):
        y = SY + 470 + i * 190
        rrect(c, SX + 40, y, SW - 80, 160, 34); c.set_source_rgba(1, 1, 1, 0.88); c.fill()
        c.arc(SX + 120, y + 80, 44, 0, 2 * math.pi); c.set_source_rgb(0.85, 0.2, 0.25) if i < 2 else c.set_source_rgb(0.2, 0.6, 0.55); c.fill()
        text(c, t, SX + 190, y + 70, 46, (0.1, 0.1, 0.1), True)
        text(c, sub, SX + 190, y + 125, 38, (0.75, 0.1, 0.1) if i < 2 else (0.2, 0.2, 0.2), i == 0)
    c.restore(); return s


def pix():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    SX, SY, SW, SH = phone(c, (0.96, 0.97, 0.96))
    cx = SX + SW / 2; TEAL = (0.2, 0.62, 0.56)
    rrect(c, SX, SY, SW, 170, 0); c.set_source_rgb(*TEAL); c.fill()
    text(c, 'Pix', SX + 50, SY + 120, 64, (1, 1, 1), True)
    c.arc(cx, SY + 420, 100, 0, 2 * math.pi); c.set_source_rgb(*TEAL); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(20); c.move_to(cx - 45, SY + 420); c.line_to(cx - 10, SY + 455); c.line_to(cx + 50, SY + 385); c.stroke()
    text(c, 'Pix enviado', cx, SY + 640, 64, (0.1, 0.1, 0.1), True, True)
    text(c, 'R$ 50,00', cx, SY + 790, 120, (0.1, 0.1, 0.1), True, True)
    text(c, 'para', cx, SY + 880, 40, (0.45, 0.45, 0.45), False, True)
    text(c, 'Nonato', cx, SY + 950, 60, (0.1, 0.1, 0.1), True, True)
    text(c, 'sábado, 04:10', cx, SY + 1040, 40, (0.45, 0.45, 0.45), False, True)
    rrect(c, SX + 60, SY + 1110, SW - 120, 110, 24); c.set_source_rgb(0.95, 0.95, 0.93); c.fill()
    text(c, 'Mensagem: "meu melhor amigo"', cx, SY + 1180, 36, (0.3, 0.3, 0.3), False, True)
    c.restore(); return s


for name, f in [('video_ep10', video), ('calls_ep10', calls), ('pix_ep10', pix)]:
    f().write_to_png(OUT + name + '.png'); print('wrote', OUT + name + '.png')
