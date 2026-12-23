"""Posting nº 22 "A Academia do Davi": close-up drawn in code (made-up bank, no real brands).
selfie_ad   Davi's "gym" post on his phone: the photo is him eating a pastel at the pastelaria (crop of the flashback)
fatura_ad   Cláudia's credit-card bill: ACADEMIA SHAPE TOTAL R$ 149,00 vs PASTELARIA DO CHINA (23x) R$ 312,00
+ flashback scene_pastelaria.png → cards/pastelaria_ad.png
usage: python3 tools/cards_ep22.py"""
import cairocffi as cairo, sys
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text, backdrop, phone = c8.W, c8.H, c8.rrect, c8.text, c8.backdrop, c8.phone
INK = (0.12, 0.12, 0.14)


def fatura():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.rectangle(0, 0, W, H); c.set_source_rgb(0.98, 0.83, 0.25); c.fill()          # her yellow dress behind the paper
    c.set_source_rgb(1, 1, 1)
    for x, y in [(80, 120), (820, 300), (140, 1560), (860, 1500), (60, 800), (880, 980)]:
        c.arc(x, y, 34, 0, 6.3); c.fill()
    c.save(); c.translate(W / 2, H / 2); c.rotate(-0.03)
    rrect(c, -380, -640, 760, 1280, 14); c.set_source_rgb(1, 1, 1); c.fill_preserve()
    c.set_source_rgb(0.7, 0.7, 0.7); c.set_line_width(4); c.stroke()
    c.rectangle(-380, -640, 760, 130); c.set_source_rgb(0.15, 0.25, 0.55); c.fill()
    text(c, 'BANCO BRASILEIRÃO', 0, -590, 40, (1, 1, 1), True, True)
    text(c, 'FATURA DO CARTÃO · DEZEMBRO', 0, -535, 30, (1, 1, 1), False, True)
    rows = [('02/12', 'ACADEMIA SHAPE TOTAL', 'R$ 149,00', False)]
    for d, v in [('02/12', '12,00'), ('03/12', '15,50'), ('04/12', '12,00'), ('05/12', '19,00'), ('06/12', '12,00'),
                 ('08/12', '15,50'), ('09/12', '12,00'), ('10/12', '15,50'), ('11/12', '12,00')]:
        rows.append((d, 'PASTELARIA DO CHINA', 'R$ ' + v, True))
    y = -440
    for d, name, v, past in rows:
        text(c, d, -340, y, 30, INK); text(c, name, -230, y, 30, INK, past)
        c.set_font_size(30); c.move_to(340 - c.text_extents(v)[4], y); c.show_text(v)
        y += 62
    text(c, '...', 0, y, 40, INK, True, True); y += 70
    c.set_source_rgb(0.75, 0.75, 0.75); c.rectangle(-350, y - 30, 700, 4); c.fill(); y += 40
    # the two totals, highlighted
    for name, v, hl, sz in [('ACADEMIA SHAPE TOTAL', 'R$ 149,00', (0.85, 0.95, 1.0), 34),
                            ('PASTELARIA DO CHINA (23x)', 'R$ 312,00', (1.0, 0.95, 0.3), 36)]:
        c.rectangle(-360, y - 50, 720, 120); c.set_source_rgb(*hl); c.fill()
        text(c, name, -340, y, sz, INK, True)
        c.set_font_size(52); c.select_font_face(c8.SANS, 0, 1); c.set_source_rgb(0.8, 0.1, 0.1) if '312' in v else c.set_source_rgb(*INK)
        c.move_to(340 - c.text_extents(v)[4], y + 55); c.show_text(v)
        y += 150
    # red pen circle around the pastel total
    c.set_source_rgba(0.85, 0.1, 0.1, 0.9); c.set_line_width(9)
    c.save(); c.translate(0, y - 140); c.scale(1.0, 0.24); c.arc(0, 0, 395, 0, 6.3); c.restore(); c.stroke()
    c.restore()
    return s


def selfie():
    from PIL import Image as _I
    _I.open('public/kit3/src/scene_pastelaria.png').convert('RGB').crop((0, 120, 760, 880)).resize((760, 760)).save('/tmp/selfie_ad.png')
    ph = cairo.ImageSurface.create_from_png('/tmp/selfie_ad.png')
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (1, 1, 1))
    c.rectangle(PX, PY, PW_, 170); c.set_source_rgb(0.98, 0.98, 0.98); c.fill()
    text(c, 'Fotos', PX + 50, PY + 115, 56, INK, True)
    c.arc(PX + 85, PY + 250, 45, 0, 6.3); c.set_source_rgb(0.95, 0.6, 0.2); c.fill()
    text(c, 'davi.shape', PX + 150, PY + 266, 42, INK, True)
    c.save(); c.translate(PX + (PW_ - 760) / 2, PY + 320); c.set_source_surface(ph, 0, 0); c.paint(); c.restore()
    y = PY + 320 + 760 + 80
    c.set_source_rgb(0.9, 0.15, 0.25)                                   # a heart, then the likes
    x, r = PX + 70, 22
    c.move_to(x, y + r * 0.9); c.curve_to(x - r * 1.6, y - r * 0.2, x - r * 0.6, y - r * 1.3, x, y - r * 0.35)
    c.curve_to(x + r * 0.6, y - r * 1.3, x + r * 1.6, y - r * 0.2, x, y + r * 0.9); c.fill()
    text(c, '3 curtidas', PX + 120, y + 14, 38, INK, True)
    text(c, 'Dia 30 de academia. Foco total!', PX + 50, y + 95, 38, INK, True)
    text(c, '#shapeseco #dieta #nopainnogain', PX + 50, y + 160, 40, (0.15, 0.35, 0.7))
    text(c, 'Há 5 minutos', PX + 50, y + 225, 32, (0.5, 0.5, 0.5))
    c.restore(); return s


selfie().write_to_png('public/kit3/cards/selfie_ad.png')
fatura().write_to_png('public/kit3/cards/fatura_ad.png')
from PIL import Image
Image.open('public/kit3/src/scene_pastelaria.png').convert('RGB').resize((W, H)).save('public/kit3/cards/pastelaria_ad.png')
print('wrote selfie_ad, fatura_ad, pastelaria_ad')
