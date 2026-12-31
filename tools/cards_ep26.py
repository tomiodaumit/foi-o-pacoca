"""Posting nº 26 "A Dieta da Bia": phone close-up drawn in code (generic bank look, no real app names or logos).
pix_db   Bia's phone: Pix recebido R$ 60,00 de DAVI, "parcela da centrífuga ;)"
+ flashback scene_caipi.png (MAHfPbrH8BA) → cards/caipi_db.png
usage: python3 tools/cards_ep26.py"""
import cairocffi as cairo
import sys
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text, backdrop, phone = c8.W, c8.H, c8.rrect, c8.text, c8.backdrop, c8.phone
INK = (0.12, 0.12, 0.14); GREY = (0.5, 0.5, 0.5); GREEN = (0.1, 0.55, 0.3)


def pix():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (1, 1, 1))
    c.rectangle(PX, PY, PW_, 520); c.set_source_rgb(0.55, 0.2, 0.5); c.fill()
    c.arc(PX + PW_ / 2, PY + 200, 85, 0, 6.3); c.set_source_rgb(0.3, 0.8, 0.45); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(18); c.move_to(PX + PW_ / 2 - 40, PY + 200); c.line_to(PX + PW_ / 2 - 8, PY + 235)
    c.line_to(PX + PW_ / 2 + 45, PY + 165); c.stroke()
    text(c, 'Pix recebido!', PX + PW_ / 2, PY + 380, 62, (1, 1, 1), True, True)
    text(c, 'R$ 60,00', PX + PW_ / 2, PY + 470, 56, (1, 1, 1), True, True)
    y = PY + 620
    for lab, val, col in [('De', 'DAVI', GREEN), ('Instituição', 'BANCO BRASILEIRÃO', INK),
                          ('Data', 'hoje, 10:12', INK), ('Descrição', 'parcela da centrífuga ;)', INK)]:
        text(c, lab, PX + 60, y, 34, GREY); y += 58
        text(c, val, PX + 60, y, 46 if lab == 'De' else 38, col, True); y += 52
        c.set_source_rgb(0.88, 0.88, 0.88); c.rectangle(PX + 60, y, PW_ - 120, 3); c.fill(); y += 60
    c.restore(); return s


pix().write_to_png('public/kit3/cards/pix_db.png')
from PIL import Image
Image.open('public/kit3/src/scene_caipi.png').convert('RGB').resize((944, 1680)).save('public/kit3/cards/caipi_db.png')
print('wrote pix_db, caipi_db')
