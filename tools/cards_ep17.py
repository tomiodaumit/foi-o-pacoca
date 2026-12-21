"""Posting nº 17 "A Dieta Começa Hoje": close-ups drawn in code (no real brands).
balanca_dc   bathroom scale seen from above, display 98,4 kg
relogio_dc   Cláudia's smartwatch: 03:12 · 4.000 passos · "cama → geladeira"
academias_dc phone, "Minhas academias": three made-up gyms, each "Última visita: nunca"
usage: python3 tools/cards_ep17.py"""
import cairocffi as cairo, sys, math
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text, backdrop, phone = c8.W, c8.H, c8.rrect, c8.text, c8.backdrop, c8.phone


def balanca():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.rectangle(0, 0, W, H); c.set_source_rgb(0.62, 0.75, 0.82); c.fill()           # bathroom tiles
    c.set_source_rgb(0.55, 0.68, 0.75); c.set_line_width(4)
    for x in range(0, W, 180): c.move_to(x, 0); c.line_to(x, H); c.stroke()
    for y in range(0, H, 180): c.move_to(0, y); c.line_to(W, y); c.stroke()
    rrect(c, 140, 520, W - 280, 900, 80); c.set_source_rgb(0.97, 0.97, 0.97); c.fill_preserve()
    c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(10); c.stroke()
    rrect(c, 290, 620, W - 580, 230, 30); c.set_source_rgb(0.12, 0.15, 0.13); c.fill()
    text(c, '98,4', W / 2 - 30, 790, 150, (0.55, 1.0, 0.6), True, True); text(c, 'kg', W / 2 + 190, 790, 60, (0.55, 1.0, 0.6), True, True)
    for fx in (W / 2 - 190, W / 2 + 190):                                            # two big sneakers on it
        c.new_path(); c.save(); c.translate(fx, 1150); c.scale(1, 1.9); c.arc(0, 0, 105, 0, 2 * math.pi); c.restore()
        c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(9); c.stroke()
    return s


def relogio():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    c.rectangle(W / 2 - 150, 0, 300, H); c.set_source_rgb(0.98, 0.82, 0.68); c.fill()   # her arm
    c.rectangle(W / 2 - 120, 300, 240, 1080); c.set_source_rgb(0.2, 0.2, 0.25); c.fill()  # strap
    rrect(c, W / 2 - 230, 520, 460, 560, 90); c.set_source_rgb(0.1, 0.1, 0.12); c.fill()
    rrect(c, W / 2 - 200, 550, 400, 500, 70); c.set_source_rgb(0, 0, 0); c.fill()
    text(c, '03:12', W / 2, 660, 90, (1, 1, 1), True, True)
    text(c, '4.000', W / 2, 820, 120, (0.4, 1, 0.5), True, True)
    text(c, 'passos', W / 2, 900, 56, (0.4, 1, 0.5), False, True)
    text(c, 'cama → geladeira', W / 2, 1000, 40, (0.8, 0.8, 0.8), False, True)
    return s


def academias():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (0.96, 0.96, 0.97))
    c.rectangle(PX, PY, PW_, 200); c.set_source_rgb(0.85, 0.2, 0.2); c.fill()
    text(c, 'Minhas academias', PX + 60, PY + 125, 56, (1, 1, 1), True)
    y = PY + 250
    for name, price in [('Força Total', 'R$ 99/mês'), ('Fit Mais', 'R$ 129/mês'), ('Shape Rio', 'R$ 89/mês')]:
        rrect(c, PX + 40, y, PW_ - 80, 250, 26); c.set_source_rgb(1, 1, 1); c.fill()
        text(c, name, PX + 80, y + 80, 52, (0.1, 0.1, 0.1), True)
        text(c, price + ' · ativo', PX + 80, y + 145, 40, (0.35, 0.35, 0.35))
        text(c, 'Última visita: nunca', PX + 80, y + 210, 42, (0.85, 0.2, 0.2), True)
        y += 290
    c.restore(); return s


balanca().write_to_png('public/kit3/cards/balanca_dc.png')
relogio().write_to_png('public/kit3/cards/relogio_dc.png')
academias().write_to_png('public/kit3/cards/academias_dc.png')
from PIL import Image
Image.open('public/kit3/src/scene_marcao_pernil.png').convert('RGB').resize((W, H)).save('public/kit3/cards/pernil_dc.png')
print('wrote balanca_dc, relogio_dc, academias_dc, pernil_dc')
