"""Ep. 9 (posting nº 9) "O Uber Cancelou": phone close-ups (1080x1920), cairo, made-up ride app "VaiJá" (no real brand).
  cancel_ep9.png   - B06: ride cancelled by the driver, reason: passenger with a low rating
  rating_ep9.png   - D05: Bia's profile, ★ 4,2
  accepted_ep9.png - B08: ride accepted, Rodrigo, carro prata
  tarifa_ep9.png   - B11: surge pricing 2,8x
usage: python3 tools/cards_ep9.py"""
import math, cairocffi as cairo, cv2, numpy as np
import importlib.util
spec = importlib.util.spec_from_file_location('c8', 'tools/cards_ep8.py')
src = open('tools/cards_ep8.py').read().split("\nfor name, f in")[0]
ns = {}; exec(src, ns)
W, H, rrect, text, phone = ns['W'], ns['H'], ns['rrect'], ns['text'], ns['phone']
OUT = 'public/kit3/cards/'
PURPLE = (0.42, 0.2, 0.75)


def backdrop(c, setfile='public/kit3/src/set_street.png', blur=18, dim=0.45):
    bg = cv2.resize(cv2.imread(setfile), (W, H)); bg = (cv2.GaussianBlur(bg, (0, 0), blur) * dim).astype(np.uint8)
    rgba = np.dstack([bg, np.full(bg.shape[:2], 255, np.uint8)])
    c.set_source_surface(cairo.ImageSurface.create_for_data(bytearray(rgba.tobytes()), cairo.FORMAT_ARGB32, W, H), 0, 0); c.paint()


def app(setfile='public/kit3/src/set_street.png'):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c, setfile)
    SX, SY, SW, SH = phone(c, (0.93, 0.93, 0.9))
    # a simple map: blocks and streets, a route
    for i in range(7):
        for j in range(10):
            rrect(c, SX + 20 + i * 120, SY + 20 + j * 150, 100, 130, 10); c.set_source_rgb(0.86, 0.86, 0.82); c.fill()
    c.set_source_rgb(*PURPLE); c.set_line_width(12); c.move_to(SX + 130, SY + 900); c.line_to(SX + 130, SY + 560)
    c.line_to(SX + 610, SY + 560); c.line_to(SX + 610, SY + 260); c.stroke()
    c.arc(SX + 130, SY + 900, 26, 0, 2 * math.pi); c.fill()
    rrect(c, SX, SY, SW, 170, 0); c.set_source_rgb(*PURPLE); c.fill()
    text(c, 'VaiJá', SX + 50, SY + 120, 60, (1, 1, 1), True)
    return s, c, SX, SY, SW, SH


def sheet(c, SX, SY, SW, SH, top=980):
    rrect(c, SX, SY + top, SW, SH - top + 80, 60); c.set_source_rgb(1, 1, 1); c.fill()
    return SY + top


def stars(c, x, y, r, n_full, rgb=(1, 0.75, 0.1)):
    for k in range(5):
        cx = x + k * r * 2.3; c.move_to(cx, y - r)
        for p in range(1, 10):
            a = -math.pi / 2 + p * math.pi / 5; rr = r if p % 2 == 0 else r * 0.45
            c.line_to(cx + rr * math.cos(a), y + rr * math.sin(a))
        c.close_path(); c.set_source_rgb(*rgb) if k < n_full else c.set_source_rgb(0.82, 0.82, 0.82); c.fill()


def cancel():
    s, c, SX, SY, SW, SH = app(); y = sheet(c, SX, SY, SW, SH); cx = SX + SW / 2
    c.arc(cx, y + 150, 80, 0, 2 * math.pi); c.set_source_rgb(0.85, 0.15, 0.15); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(18)
    c.move_to(cx - 32, y + 118); c.line_to(cx + 32, y + 182); c.move_to(cx + 32, y + 118); c.line_to(cx - 32, y + 182); c.stroke()
    text(c, 'Corrida cancelada', cx, y + 330, 62, (0.1, 0.1, 0.1), True, True)
    text(c, 'pelo motorista', cx, y + 400, 46, (0.3, 0.3, 0.3), False, True)
    rrect(c, SX + 60, y + 460, SW - 120, 150, 26); c.set_source_rgb(0.97, 0.93, 0.93); c.fill()
    text(c, 'Motivo:', SX + 100, y + 520, 36, (0.45, 0.45, 0.45))
    text(c, 'passageira com avaliação baixa', SX + 100, y + 578, 35, (0.6, 0.1, 0.1), True)
    text(c, '6ª tentativa', cx, y + 690, 36, (0.45, 0.45, 0.45), False, True)
    c.restore(); return s


def rating():
    s, c, SX, SY, SW, SH = app(); y = sheet(c, SX, SY, SW, SH, 700); cx = SX + SW / 2
    c.arc(cx, y + 170, 110, 0, 2 * math.pi); c.set_source_rgb(0.98, 0.55, 0.7); c.fill()
    text(c, 'B', cx, y + 205, 100, (1, 1, 1), True, True)
    text(c, 'Bia', cx, y + 380, 66, (0.1, 0.1, 0.1), True, True)
    text(c, '4,2', cx, y + 560, 150, (0.85, 0.15, 0.15), True, True)
    stars(c, cx - 230, y + 660, 40, 4)
    text(c, 'Sua avaliação como passageira', cx, y + 780, 38, (0.45, 0.45, 0.45), False, True)
    c.restore(); return s


def accepted():
    s, c, SX, SY, SW, SH = app(); y = sheet(c, SX, SY, SW, SH); cx = SX + SW / 2
    rrect(c, SX + 60, y + 60, SW - 120, 90, 45); c.set_source_rgb(0.2, 0.7, 0.4); c.fill()
    text(c, 'Corrida aceita!', cx, y + 122, 48, (1, 1, 1), True, True)
    c.arc(SX + 170, y + 300, 90, 0, 2 * math.pi); c.set_source_rgb(0.55, 0.75, 0.95); c.fill()
    text(c, 'R', SX + 170, y + 335, 90, (1, 1, 1), True, True)
    text(c, 'Rodrigo', SX + 300, y + 285, 64, (0.1, 0.1, 0.1), True)
    stars(c, SX + 320, y + 345, 22, 5); text(c, '4,9', SX + 590, y + 360, 38, (0.3, 0.3, 0.3))
    text(c, 'Carro prata', SX + 80, y + 500, 46, (0.1, 0.1, 0.1), True)
    rrect(c, SX + 500, y + 450, 260, 70, 12); c.set_source_rgb(0.15, 0.15, 0.15); c.fill()
    text(c, 'RJX 2O24', SX + 630, y + 500, 38, (1, 1, 1), True, True)
    text(c, 'Chega em 2 min', SX + 80, y + 590, 42, (0.2, 0.55, 0.3), True)
    c.restore(); return s


def tarifa():
    s, c, SX, SY, SW, SH = app('public/kit3/src/set_street_dusk.png'); y = sheet(c, SX, SY, SW, SH, 900); cx = SX + SW / 2
    rrect(c, SX + 60, y + 70, SW - 120, 100, 50); c.set_source_rgb(0.95, 0.45, 0.1); c.fill()
    text(c, 'Tarifa dinâmica 2,8x', cx, y + 140, 52, (1, 1, 1), True, True)
    text(c, 'R$ 87,40', cx, y + 340, 130, (0.1, 0.1, 0.1), True, True)
    text(c, 'Demanda alta na sua região', cx, y + 430, 40, (0.45, 0.45, 0.45), False, True)
    text(c, 'Motorista: Rodrigo', cx, y + 520, 40, (0.3, 0.3, 0.3), False, True)
    c.restore(); return s


for name, f in [('cancel_ep9', cancel), ('rating_ep9', rating), ('accepted_ep9', accepted), ('tarifa_ep9', tarifa)]:
    f().write_to_png(OUT + name + '.png'); print('wrote', OUT + name + '.png')
