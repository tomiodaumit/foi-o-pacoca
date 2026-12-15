"""Ep. 4 "Mandei no Grupo Errado": full-frame phone close-ups (1080x1920) of the family group chat, drawn with cairo.
Generic chat-app look (no real app's logo or name). Dirce's 5-minute voice message, "Visto por 40", Marcão typing;
reply=True adds Cláudia's thumbs-up ("joinha") as the newest message.
usage: python3 tools/chat_card.py -> public/kit3/cards/chat_grupo.png, chat_grupo_joinha.png"""
import math, cairocffi as cairo, cv2, numpy as np

W, H = 1080, 1920
OUT = 'public/kit3/cards/'
SANS = 'DejaVu Sans'


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def text(c, s, x, y, size, rgb=(0.1, 0.1, 0.1), bold=False):
    c.select_font_face(SANS, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); c.set_source_rgb(*rgb); c.move_to(x, y); c.show_text(s)


def thumbs_up(c, x, y, s):
    """a simple yellow thumbs-up drawn with shapes (the 'joinha')"""
    c.save(); c.translate(x, y); c.scale(s, s)
    yel, ol = (1.0, 0.80, 0.25), (0.55, 0.38, 0.05)
    # fist
    rrect(c, -0.55, -0.1, 1.1, 1.0, 0.25); c.set_source_rgb(*yel); c.fill_preserve(); c.set_source_rgb(*ol); c.set_line_width(0.06); c.stroke()
    # thumb
    c.move_to(-0.35, -0.08); c.curve_to(-0.35, -0.6, -0.15, -1.05, 0.05, -1.0); c.curve_to(0.25, -0.95, 0.2, -0.55, 0.12, -0.1)
    c.close_path(); c.set_source_rgb(*yel); c.fill_preserve(); c.set_source_rgb(*ol); c.stroke()
    # finger lines
    for k in range(3):
        c.move_to(-0.5, 0.2 + k * 0.22); c.line_to(0.1, 0.2 + k * 0.22); c.stroke()
    # cuff
    rrect(c, 0.55, -0.05, 0.3, 0.95, 0.08); c.set_source_rgb(0.25, 0.55, 0.95); c.fill_preserve(); c.set_source_rgb(*ol); c.stroke()
    c.restore()


def card(reply):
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
    c.set_source_rgb(0.93, 0.90, 0.85); c.paint()                       # chat wallpaper
    rng = np.random.default_rng(7)
    for i in range(70):                                                 # faint scattered doodles
        c.arc(SX + rng.uniform(20, SW - 20), SY + rng.uniform(260, SH - 180), rng.uniform(6, 14), 0, 2 * math.pi)
        c.set_source_rgba(0.8, 0.77, 0.7, 0.5); c.fill()
    # header
    c.rectangle(SX, SY, SW, 230); c.set_source_rgb(0.12, 0.45, 0.38); c.fill()
    text(c, '<', SX + 30, SY + 165, 60, (1, 1, 1), True)
    c.arc(SX + 140, SY + 145, 48, 0, 2 * math.pi); c.set_source_rgb(0.95, 0.75, 0.3); c.fill()
    text(c, 'F', SX + 122, SY + 166, 54, (1, 1, 1), True)
    text(c, 'Família', SX + 210, SY + 135, 48, (1, 1, 1), True)
    text(c, 'Marcão está digitando...', SX + 210, SY + 190, 32, (0.8, 1, 0.9))
    # date chip
    rrect(c, SX + SW / 2 - 70, SY + 280, 140, 56, 20); c.set_source_rgb(0.85, 0.92, 0.97); c.fill()
    text(c, 'HOJE', SX + SW / 2 - 42, SY + 320, 30, (0.3, 0.4, 0.5), True)
    # Dirce's voice message (outgoing bubble, right)
    bx, by, bw, bh = SX + 150, SY + 420, SW - 190, 190
    rrect(c, bx, by, bw, bh, 30); c.set_source_rgb(0.86, 0.97, 0.78); c.fill()
    c.arc(bx + 80, by + 85, 42, 0, 2 * math.pi); c.set_source_rgb(0.12, 0.45, 0.38); c.fill()
    c.move_to(bx + 68, by + 62); c.line_to(bx + 68, by + 108); c.line_to(bx + 102, by + 85); c.close_path()
    c.set_source_rgb(1, 1, 1); c.fill()
    for k in range(34):                                                  # waveform
        hh = 10 + 38 * abs(math.sin(k * 0.9) * math.cos(k * 0.37))
        c.rectangle(bx + 150 + k * 13, by + 85 - hh / 2, 7, hh); c.set_source_rgb(0.35, 0.5, 0.45); c.fill()
    text(c, '5:02', bx + 150, by + 165, 30, (0.35, 0.4, 0.4))
    text(c, '16:42', bx + bw - 200, by + 165, 28, (0.35, 0.4, 0.4))
    for dx in (0, 16):                                                   # two blue ticks
        c.move_to(bx + bw - 90 + dx, by + 150); c.line_to(bx + bw - 78 + dx, by + 162); c.line_to(bx + bw - 55 + dx, by + 135)
        c.set_source_rgb(0.2, 0.6, 0.95); c.set_line_width(5); c.stroke()
    text(c, 'Visto por 40', bx + bw - 230, by + bh + 50, 30, (0.4, 0.4, 0.4))
    if reply:
        # Cláudia's thumbs-up (incoming bubble, left)
        qx, qy, qw, qh = SX + 40, by + bh + 110, 360, 300
        rrect(c, qx, qy, qw, qh, 30); c.set_source_rgb(1, 1, 1); c.fill()
        text(c, 'Cláudia', qx + 30, qy + 55, 34, (0.85, 0.3, 0.45), True)
        thumbs_up(c, qx + 170, qy + 185, 85)
        text(c, '16:43', qx + qw - 110, qy + qh - 20, 26, (0.45, 0.45, 0.45))
    # input bar
    MY = SY + SH - 160
    rrect(c, SX + 30, MY, SW - 160, 100, 50); c.set_source_rgb(1, 1, 1); c.fill()
    text(c, 'Mensagem', SX + 90, MY + 63, 36, (0.55, 0.55, 0.55))
    c.arc(SX + SW - 70, MY + 50, 50, 0, 2 * math.pi); c.set_source_rgb(0.12, 0.45, 0.38); c.fill()
    c.restore()
    return s


for reply, name in [(False, 'chat_grupo.png'), (True, 'chat_grupo_joinha.png')]:
    card(reply).write_to_png(OUT + name); print('wrote', OUT + name)
