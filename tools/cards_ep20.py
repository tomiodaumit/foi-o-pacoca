"""Posting nº 20 "Ensaio do Bloco": the building's group chat on Cláudia's phone at midnight (made-up names).
grupo_eb   "Condomínio Ed. Primavera": 302 complains, then "Chamei a polícia."
usage: python3 tools/cards_ep20.py"""
import cairocffi as cairo, sys
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text, backdrop, phone = c8.W, c8.H, c8.rrect, c8.text, c8.backdrop, c8.phone


def grupo():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (0.93, 0.9, 0.86))
    c.rectangle(PX, PY, PW_, 190); c.set_source_rgb(0.2, 0.45, 0.4); c.fill()
    text(c, 'Condomínio Ed. Primavera', PX + 50, PY + 95, 46, (1, 1, 1), True)
    text(c, '48 participantes', PX + 50, PY + 150, 34, (0.85, 0.95, 0.9))
    y = PY + 240
    for who, msg, t in [('Dona Zuleide 101', ['Que barulho é esse??'], '23:48'),
                        ('Vizinho do 302', ['Tem um SURDO tocando', 'no prédio. À meia-noite.'], '23:55'),
                        ('Vizinho do 302', ['Chamei a polícia.'], '00:01')]:
        hh = 95 + 62 * len(msg)
        rrect(c, PX + 40, y, PW_ - 140, hh, 24); c.set_source_rgb(1, 1, 1); c.fill()
        text(c, who, PX + 75, y + 50, 34, (0.75, 0.25, 0.3) if '302' in who else (0.2, 0.45, 0.7), True)
        yy = y + 105
        for m in msg:
            text(c, m, PX + 75, yy, 46 if 'polícia' not in m else 52, (0.1, 0.1, 0.1), 'polícia' in m); yy += 62
        text(c, t, PX + PW_ - 210, y + hh - 18, 28, (0.5, 0.5, 0.5))
        y += hh + 26
    c.restore(); return s


grupo().write_to_png('public/kit3/cards/grupo_eb.png')
from PIL import Image
Image.open('public/kit3/src/scene_ensaio.png').convert('RGB').resize((W, H)).save('public/kit3/cards/ensaio_eb.png')
print('wrote grupo_eb, ensaio_eb')
