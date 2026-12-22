"""Posting nº 21 "O Churrasco do Jorge": close-up drawn in code (made-up supermarket, no real brands).
etiqueta_cj   the picanha on its foam tray, with the sticker: PICANHA BOVINA · PROMOÇÃO · R$ 29,90 · LEVE 2
+ flashback scene_lavando.png → cards/lavando_cj.png
usage: python3 tools/cards_ep21.py"""
import cairocffi as cairo, sys, math
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text = c8.W, c8.H, c8.rrect, c8.text


def etiqueta():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.rectangle(0, 0, W, H); c.set_source_rgb(0.95, 0.95, 0.95); c.fill()            # white plastic table
    c.set_source_rgb(0.88, 0.88, 0.88)
    for y in range(0, H, 140): c.rectangle(0, y, W, 6); c.fill()
    rrect(c, 110, 330, W - 220, 1160, 60); c.set_source_rgb(1, 1, 1); c.fill_preserve()   # foam tray
    c.set_source_rgb(0.75, 0.75, 0.75); c.set_line_width(8); c.stroke()
    c.save(); c.translate(W / 2, 900); c.scale(1.25, 1)                                # the picanha: red meat + fat cap
    c.arc(0, 0, 300, 0, 2 * math.pi); c.set_source_rgb(0.98, 0.93, 0.85); c.fill()
    c.arc(0, 40, 255, 0, 2 * math.pi); c.set_source_rgb(0.78, 0.18, 0.22); c.fill()
    c.set_source_rgb(0.9, 0.45, 0.5); c.set_line_width(5)
    for i in range(7):
        c.move_to(-200 + i * 60, -120 + i * 10); c.curve_to(-140 + i * 60, -40, -180 + i * 60, 60, -120 + i * 60, 160); c.stroke()
    c.restore()
    c.save(); c.translate(W / 2 + 40, 640); c.rotate(-0.08)                            # the sticker
    rrect(c, -330, -170, 660, 340, 20); c.set_source_rgb(1, 0.95, 0.3); c.fill_preserve()
    c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(6); c.stroke()
    text(c, 'PICANHA BOVINA', 0, -95, 48, (0.1, 0.1, 0.1), True, True)
    c.rectangle(-330, -60, 660, 70); c.set_source_rgb(0.85, 0.1, 0.1); c.fill()
    text(c, 'PROMOÇÃO', 0, -8, 50, (1, 1, 1), True, True)
    text(c, 'R$ 29,90', 0, 110, 110, (0.85, 0.1, 0.1), True, True)
    text(c, 'LEVE 2', 0, 155, 36, (0.1, 0.1, 0.1), True, True)
    c.restore()
    return s


etiqueta().write_to_png('public/kit3/cards/etiqueta_cj.png')
from PIL import Image
Image.open('public/kit3/src/scene_lavando.png').convert('RGB').resize((W, H)).save('public/kit3/cards/lavando_cj.png')
print('wrote etiqueta_cj, lavando_cj')
