"""Ep. 8 "O Pix do Davi": full-frame close-ups (1080x1920), drawn with cairo, generic looks (no real app, bank or
broadcaster names or logos; the betting app is the fictional "BetZão").
  pix_ep8.png  - Cláudia's bank app: Pix enviado, R$ 150,00 para Davi, message "livro da faculdade"
  bet_ep8.png  - Davi's lock screen: Pix recebido + BetZão "Aposta confirmada! Vasco vence por 3 x 0"
  tv_ep8.png   - the TV: FIM DE JOGO, VASCO 0 x 3 BOTAFOGO (the bet, inverted: user)
usage: python3 tools/cards_ep8.py"""
import math, cairocffi as cairo, cv2, numpy as np

W, H = 1080, 1920
OUT = 'public/kit3/cards/'
SANS = 'DejaVu Sans'


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def text(c, s, x, y, size, rgb=(0.1, 0.1, 0.1), bold=False, centre=False):
    c.select_font_face(SANS, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); c.set_source_rgb(*rgb)
    if centre: x -= c.text_extents(s)[4] / 2
    c.move_to(x, y); c.show_text(s)


def backdrop(c, blur=18, dim=0.45):
    bg = cv2.resize(cv2.imread('public/kit3/src/set_sofa.png'), (W, H))
    bg = (cv2.GaussianBlur(bg, (0, 0), blur) * dim).astype(np.uint8)
    rgba = np.dstack([bg, np.full(bg.shape[:2], 255, np.uint8)])
    c.set_source_surface(cairo.ImageSurface.create_for_data(bytearray(rgba.tobytes()), cairo.FORMAT_ARGB32, W, H), 0, 0)
    c.paint()


def phone(c, screen_rgb):
    PX, PY, PW, PH = 110, 70, 860, 1780
    rrect(c, PX, PY, PW, PH, 90); c.set_source_rgb(0.06, 0.06, 0.07); c.fill()
    SX, SY, SW, SH = PX + 22, PY + 22, PW - 44, PH - 44
    rrect(c, SX, SY, SW, SH, 70); c.save(); c.clip(); c.set_source_rgb(*screen_rgb); c.paint()
    return SX, SY, SW, SH


def pix():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    SX, SY, SW, SH = phone(c, (0.97, 0.96, 0.94))
    c.rectangle(SX, SY, SW, 200); c.set_source_rgb(0.93, 0.45, 0.12); c.fill()
    text(c, 'Banco', SX + 50, SY + 135, 52, (1, 1, 1), True)
    cx = SX + SW / 2
    c.arc(cx, SY + 470, 120, 0, 2 * math.pi); c.set_source_rgb(0.2, 0.7, 0.4); c.fill()
    c.set_line_width(22); c.set_source_rgb(1, 1, 1); c.move_to(cx - 55, SY + 470); c.line_to(cx - 12, SY + 515)
    c.line_to(cx + 62, SY + 425); c.stroke()
    text(c, 'Pix enviado!', cx, SY + 700, 64, (0.1, 0.1, 0.1), True, True)
    text(c, 'R$ 150,00', cx, SY + 840, 96, (0.1, 0.1, 0.1), True, True)
    text(c, 'para', cx, SY + 940, 40, (0.45, 0.45, 0.45), False, True)
    text(c, 'Davi', cx, SY + 1010, 56, (0.1, 0.1, 0.1), True, True)
    rrect(c, SX + 70, SY + 1100, SW - 140, 170, 30); c.set_source_rgb(1, 1, 1); c.fill()
    text(c, 'Mensagem', SX + 110, SY + 1165, 34, (0.45, 0.45, 0.45))
    text(c, 'livro da faculdade', SX + 110, SY + 1230, 44, (0.1, 0.1, 0.1))
    text(c, 'Hoje, 21:03', cx, SY + 1360, 36, (0.45, 0.45, 0.45), False, True)
    c.restore(); return s


def bet():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    SX, SY, SW, SH = phone(c, (0.10, 0.12, 0.20))
    g = cairo.LinearGradient(0, SY, 0, SY + SH); g.add_color_stop_rgb(0, 0.12, 0.2, 0.4); g.add_color_stop_rgb(1, 0.05, 0.05, 0.12)
    c.set_source(g); c.paint()
    cx = SX + SW / 2
    text(c, '21:04', cx, SY + 330, 170, (1, 1, 1), False, True)
    text(c, 'terça-feira, 16 de dezembro', cx, SY + 410, 40, (0.85, 0.88, 0.95), False, True)

    def note(y, app, app_rgb, title, lines):
        h = 180 + 52 * len(lines)
        rrect(c, SX + 40, y, SW - 80, h, 40); c.set_source_rgba(1, 1, 1, 0.9); c.fill()
        rrect(c, SX + 75, y + 30, 54, 54, 14); c.set_source_rgb(*app_rgb); c.fill()
        text(c, app, SX + 150, y + 70, 34, (0.3, 0.3, 0.3), True)
        text(c, 'agora', SX + SW - 190, y + 70, 30, (0.45, 0.45, 0.45))
        text(c, title, SX + 80, y + 140, 42, (0.08, 0.08, 0.08), True)
        for i, ln in enumerate(lines): text(c, ln, SX + 80, y + 196 + 52 * i, 38, (0.15, 0.15, 0.15))
        return y + h + 30
    y = note(SY + 560, 'Banco', (0.93, 0.45, 0.12), 'Pix recebido', ['R$ 150,00 de Cláudia'])
    y = note(y, 'BetZão', (0.2, 0.75, 0.3), 'Aposta confirmada!', ['Vasco vence por 3 x 0', 'Valor: R$ 150,00', 'Retorno possível: R$ 4.200,00'])
    c.restore(); return s


def tv():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgb(0.12, 0.1, 0.09); c.paint()                       # dark living-room wall around the TV
    TX, TY, TW, TH = 40, 560, 1000, 640
    rrect(c, TX, TY, TW, TH, 24); c.set_source_rgb(0.03, 0.03, 0.03); c.fill()
    SX, SY, SW, SH = TX + 26, TY + 26, TW - 52, TH - 70
    c.rectangle(SX, SY, SW, SH); c.save(); c.clip()
    for i in range(10):                                                # pitch stripes
        c.rectangle(SX + i * SW / 10, SY, SW / 10, SH); c.set_source_rgb(0.16, 0.5, 0.2) if i % 2 else c.set_source_rgb(0.19, 0.56, 0.23); c.fill()
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(5); c.move_to(SX + SW / 2, SY); c.line_to(SX + SW / 2, SY + SH); c.stroke()
    c.arc(SX + SW / 2, SY + SH / 2, 110, 0, 2 * math.pi); c.stroke()
    bx, by, bw, bh = SX + 120, SY + SH / 2 - 150, SW - 240, 300
    rrect(c, bx, by, bw, bh, 20); c.set_source_rgba(0.04, 0.04, 0.08, 0.92); c.fill()
    rrect(c, bx + bw / 2 - 160, by - 46, 320, 70, 14); c.set_source_rgb(0.85, 0.1, 0.1); c.fill()
    text(c, 'FIM DE JOGO', bx + bw / 2, by + 2, 40, (1, 1, 1), True, True)
    for i, (team, goals) in enumerate([('VASCO', '0'), ('BOTAFOGO', '3')]):   # the bet (Vasco 3 x 0) inverted
        y = by + 120 + 120 * i
        text(c, team, bx + 50, y, 62, (1, 1, 1), True)
        text(c, goals, bx + bw - 90, y, 78, (1, 0.85, 0.2), True, True)
    c.set_source_rgba(1, 1, 1, 0.25); c.set_line_width(3); c.move_to(bx + 40, by + 160); c.line_to(bx + bw - 40, by + 160); c.stroke()
    c.restore()
    c.rectangle(TX + TW / 2 - 60, TY + TH, 120, 60); c.set_source_rgb(0.03, 0.03, 0.03); c.fill()
    c.rectangle(TX + TW / 2 - 220, TY + TH + 60, 440, 22); c.fill()
    return s


for name, f in [('pix_ep8', pix), ('bet_ep8', bet), ('tv_ep8', tv)]:
    f().write_to_png(OUT + name + '.png'); print('wrote', OUT + name + '.png')
