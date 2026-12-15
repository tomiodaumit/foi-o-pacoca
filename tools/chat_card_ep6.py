"""Ep. 6 "O Grupo da Família": full-frame phone close-ups (1080x1920) of the anonymous message about Cláudia's
"academia", drawn with cairo in the same generic chat-app look as tools/chat_card.py (no real app's name or logo).
Three stages, one per line Neide reads: 1 = first sentence, 2 = + "fecha na terça", 3 = + cerveja/espetinho and the
family's replies.
usage: python3 tools/chat_card_ep6.py -> public/kit3/cards/chat_ep6_1.png, _2.png, _3.png"""
import math, cairocffi as cairo, cv2, numpy as np

W, H = 1080, 1920
OUT = 'public/kit3/cards/'
SANS = 'DejaVu Sans'
LINES = [['Tem uma cunhada que fala que vai', 'pra academia toda terça...'],
         ['...mas a academia fecha na terça.'],
         ['E ela volta com cheiro de cerveja', 'e espetinho de coração.']]


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def text(c, s, x, y, size, rgb=(0.1, 0.1, 0.1), bold=False):
    c.select_font_face(SANS, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); c.set_source_rgb(*rgb); c.move_to(x, y); c.show_text(s)


def bubble(c, x, y, w, name, name_rgb, lines, time, size=38):
    h = 80 + 52 * len(lines) + 30
    rrect(c, x, y, w, h, 30); c.set_source_rgb(1, 1, 1); c.fill()
    text(c, name, x + 30, y + 52, 32, name_rgb, True)
    for i, ln in enumerate(lines):
        text(c, ln, x + 30, y + 112 + 52 * i, size)
    text(c, time, x + w - 105, y + h - 18, 26, (0.45, 0.45, 0.45))
    return y + h


def card(stage):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    bg = cv2.imread('public/kit3/src/set_sofa.png'); bg = cv2.resize(bg, (W, H)); bg = cv2.GaussianBlur(bg, (0, 0), 18)
    bg = (bg * 0.45).astype(np.uint8)
    rgba = np.dstack([bg, np.full(bg.shape[:2], 255, np.uint8)])
    img = cairo.ImageSurface.create_for_data(bytearray(rgba.tobytes()), cairo.FORMAT_ARGB32, W, H)
    c.set_source_surface(img, 0, 0); c.paint()
    PX, PY, PW, PH = 110, 70, 860, 1780
    rrect(c, PX, PY, PW, PH, 90); c.set_source_rgb(0.06, 0.06, 0.07); c.fill()
    SX, SY, SW, SH = PX + 22, PY + 22, PW - 44, PH - 44
    rrect(c, SX, SY, SW, SH, 70); c.save(); c.clip()
    c.set_source_rgb(0.93, 0.90, 0.85); c.paint()
    rng = np.random.default_rng(7)
    for i in range(70):
        c.arc(SX + rng.uniform(20, SW - 20), SY + rng.uniform(260, SH - 180), rng.uniform(6, 14), 0, 2 * math.pi)
        c.set_source_rgba(0.8, 0.77, 0.7, 0.5); c.fill()
    c.rectangle(SX, SY, SW, 230); c.set_source_rgb(0.12, 0.45, 0.38); c.fill()
    text(c, '<', SX + 30, SY + 165, 60, (1, 1, 1), True)
    c.arc(SX + 140, SY + 145, 48, 0, 2 * math.pi); c.set_source_rgb(0.95, 0.75, 0.3); c.fill()
    text(c, 'F', SX + 122, SY + 166, 54, (1, 1, 1), True)
    text(c, 'Família', SX + 210, SY + 135, 48, (1, 1, 1), True)
    text(c, '23 participantes', SX + 210, SY + 190, 32, (0.8, 1, 0.9))
    rrect(c, SX + SW / 2 - 70, SY + 280, 140, 56, 20); c.set_source_rgb(0.85, 0.92, 0.97); c.fill()
    text(c, 'HOJE', SX + SW / 2 - 42, SY + 320, 30, (0.3, 0.4, 0.5), True)
    lines = sum(LINES[:stage], [])
    y = bubble(c, SX + 30, SY + 400, SW - 90, '~ Número desconhecido', (0.55, 0.35, 0.75), lines, '21:14')
    if stage == 3:                       # the family piles on
        y = bubble(c, SX + 30, y + 30, 420, 'Jorge', (0.2, 0.5, 0.8), ['KKKKKKKKKK'], '21:15')
        y = bubble(c, SX + 30, y + 30, 360, 'Dirce', (0.85, 0.45, 0.2), ['Quem???'], '21:15')
        y = bubble(c, SX + 30, y + 30, 560, 'Marcão', (0.3, 0.6, 0.3), ['Terça eu tô em casa...'], '21:16')
    MY = SY + SH - 160
    rrect(c, SX + 30, MY, SW - 160, 100, 50); c.set_source_rgb(1, 1, 1); c.fill()
    text(c, 'Mensagem', SX + 90, MY + 63, 36, (0.55, 0.55, 0.55))
    c.arc(SX + SW - 70, MY + 50, 50, 0, 2 * math.pi); c.set_source_rgb(0.12, 0.45, 0.38); c.fill()
    c.restore()
    return s


for k in (1, 2, 3):
    card(k).write_to_png(OUT + f'chat_ep6_{k}.png'); print('wrote', OUT + f'chat_ep6_{k}.png')
