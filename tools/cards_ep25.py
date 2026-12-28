"""nº 25 "O Novo Namorado da Neide": phone close-up drawn in code (generic chat look, no real app names or logos).
pix_nn   Neide's chat with "Valdir" + a drawn red heart: her "Saudade, meu empresário", then his
         "Amor, me manda um Pix de R$ 2.000? Fiquei preso no Paraguai com a importação."
+ flashback scene_valdir.png (MAHfC6KWFHs) → cards/valdir_nn.png
usage: python3 tools/cards_ep25.py"""
import cairocffi as cairo
import sys
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text, backdrop, phone = c8.W, c8.H, c8.rrect, c8.text, c8.backdrop, c8.phone
INK = (0.12, 0.12, 0.14); GREY = (0.5, 0.5, 0.5); RED = (0.88, 0.15, 0.25)


def heart(c, x, y, r):
    c.move_to(x, y + r * 0.9)
    c.curve_to(x - r * 1.4, y, x - r * 0.7, y - r * 1.0, x, y - r * 0.35)
    c.curve_to(x + r * 0.7, y - r * 1.0, x + r * 1.4, y, x, y + r * 0.9)
    c.set_source_rgb(*RED); c.fill()


def header(c, PX, PY, PW_):
    c.rectangle(PX, PY, PW_, 210); c.set_source_rgb(0.07, 0.45, 0.38); c.fill()
    c.arc(PX + 100, PY + 115, 52, 0, 6.3); c.set_source_rgb(0.75, 0.6, 0.45); c.fill()
    text(c, 'V', PX + 100, PY + 133, 54, (1, 1, 1), True, True)
    text(c, 'Valdir', PX + 175, PY + 110, 50, (1, 1, 1), True)
    heart(c, PX + 395, PY + 92, 22)
    text(c, 'online', PX + 175, PY + 165, 34, (0.85, 0.95, 0.9))


def bubble(c, x, y, w, lines, bg=(1, 1, 1), hour='20:12'):
    h = 50 + sum(l[1] + 22 for l in lines) + 40
    rrect(c, x, y, w, h, 26); c.set_source_rgb(*bg); c.fill()
    yy = y + 40
    for t, sz, col, bold in lines:
        yy += sz; text(c, t, x + 36, yy, sz, col, bold); yy += 22
    text(c, hour, x + w - 120, y + h - 22, 28, GREY)
    return y + h + 30


def pix():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (0.93, 0.9, 0.84)); header(c, PX, PY, PW_)
    x = PX + 40; w = PW_ - 80; y = PY + 270
    y = bubble(c, PX + 160, y, w - 120, [('Saudade, meu empresário', 38, INK, False), ('cadê você amor???', 38, INK, False)],
               bg=(0.85, 0.97, 0.8), hour='19:58')
    y = bubble(c, x, y, w, [('Amor, me manda um Pix', 44, INK, True), ('de R$ 2.000?', 44, INK, True),
                            ('Fiquei preso no Paraguai', 38, INK, False), ('com a importação.', 38, INK, False)], hour='20:12')
    c.restore(); return s


pix().write_to_png('public/kit3/cards/pix_nn.png')
from PIL import Image
Image.open('public/kit3/src/scene_valdir.png').convert('RGB').resize((944, 1680)).save('public/kit3/cards/valdir_nn.png')
print('wrote pix_nn, valdir_nn')
