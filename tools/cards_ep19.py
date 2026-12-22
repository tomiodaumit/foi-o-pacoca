"""Posting nº 19 "Férias em Cabo Frio": phone close-ups drawn in code (made-up app "AlugaJá", no real brands).
anuncio_fc    the listing: a dreamy beach-house photo, "Casa Pé na Areia", ★ 4,9, R$ 39/noite, vista privilegiada, piscina
avaliacoes_fc the reviews nobody read: three ★☆☆☆☆ "Não é uma casa." …
usage: python3 tools/cards_ep19.py"""
import cairocffi as cairo, sys, math
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text, backdrop, phone = c8.W, c8.H, c8.rrect, c8.text, c8.backdrop, c8.phone
ORANGE = (0.98, 0.42, 0.2)


def header(c, PX, PY, PW_):
    c.rectangle(PX, PY, PW_, 170); c.set_source_rgb(*ORANGE); c.fill()
    text(c, 'AlugaJá', PX + 60, PY + 110, 60, (1, 1, 1), True)


def stars(c, x, y, n, size=44):
    for i in range(5):
        text(c, '★', x + i * size * 1.05, y, size, (0.98, 0.72, 0.1) if i < n else (0.8, 0.8, 0.8), True)


def anuncio():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (1, 1, 1)); header(c, PX, PY, PW_)
    x0, y0, w, h = PX + 30, PY + 200, PW_ - 60, 520                 # the "photo": white house on the sand, sea, palm
    c.save(); rrect(c, x0, y0, w, h, 24); c.clip()
    c.rectangle(x0, y0, w, h * 0.55); c.set_source_rgb(0.45, 0.78, 0.98); c.fill()
    c.rectangle(x0, y0 + h * 0.55, w, h * 0.2); c.set_source_rgb(0.1, 0.55, 0.85); c.fill()
    c.rectangle(x0, y0 + h * 0.75, w, h * 0.25); c.set_source_rgb(0.98, 0.88, 0.62); c.fill()
    c.rectangle(x0 + w * 0.45, y0 + h * 0.42, w * 0.42, h * 0.38); c.set_source_rgb(1, 1, 1); c.fill()
    c.move_to(x0 + w * 0.42, y0 + h * 0.44); c.line_to(x0 + w * 0.66, y0 + h * 0.26); c.line_to(x0 + w * 0.9, y0 + h * 0.44)
    c.close_path(); c.set_source_rgb(0.85, 0.35, 0.2); c.fill()
    c.arc(x0 + w * 0.85, y0 + h * 0.15, 45, 0, 2 * math.pi); c.set_source_rgb(1, 0.85, 0.2); c.fill()
    c.restore()
    text(c, 'Casa Pé na Areia', PX + 50, PY + 800, 58, (0.1, 0.1, 0.1), True)
    stars(c, PX + 50, PY + 870, 5); text(c, '4,9', PX + 330, PY + 870, 44, (0.2, 0.2, 0.2), True)
    y = PY + 950
    for line in ['•  Vista privilegiada', '•  Piscina', '•  Cabo Frio']:
        text(c, line, PX + 50, y, 44, (0.25, 0.25, 0.25)); y += 70
    rrect(c, PX + 40, PY + PH_ - 230, PW_ - 80, 150, 30); c.set_source_rgb(*ORANGE); c.fill()
    text(c, 'R$ 39 / noite', PX + PW_ / 2, PY + PH_ - 135, 64, (1, 1, 1), True, True)
    c.restore(); return s


def avaliacoes():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (0.96, 0.96, 0.97)); header(c, PX, PY, PW_)
    text(c, 'Avaliações', PX + 50, PY + 260, 54, (0.1, 0.1, 0.1), True)
    y = PY + 310
    for who, msg in [('Carla M.', ['Não é uma casa.']), ('Seu Jair', ['Não é uma casa.', 'É uma barraca.']),
                     ('Rafa', ['O dono mora embaixo', 'e ronca.'])]:
        hh = 120 + 62 * len(msg)
        rrect(c, PX + 40, y, PW_ - 80, hh, 24); c.set_source_rgb(1, 1, 1); c.fill()
        text(c, who, PX + 80, y + 60, 40, (0.35, 0.35, 0.35), True); stars(c, PX + 360, y + 60, 1, 38)
        yy = y + 125
        for m in msg: text(c, m, PX + 80, yy, 46, (0.1, 0.1, 0.1)); yy += 62
        y += hh + 30
    c.restore(); return s


anuncio().write_to_png('public/kit3/cards/anuncio_fc.png')
avaliacoes().write_to_png('public/kit3/cards/avaliacoes_fc.png')
print('wrote anuncio_fc, avaliacoes_fc')
