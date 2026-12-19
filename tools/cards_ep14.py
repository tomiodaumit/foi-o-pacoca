"""Posting nº 14 "Camisa da Sorte": tv_ep14_end, the TV at full time: FIM DE JOGO, RUBRO-NEGRO 0 x 4 (no club names,
crests or broadcaster). usage: python3 tools/cards_ep14.py"""
import cairocffi as cairo, sys
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
c12 = type(sys)('c12'); exec(open('tools/cards_ep12.py').read().split("\nfor k in")[0], c12.__dict__)
W, H, rrect, text = c8.W, c8.H, c8.rrect, c8.text
SX, SY, SW, SH = c12.SX, c12.SY, c12.SW, c12.SH
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
c12.frame(c); c.rectangle(SX, SY, SW, SH); c.save(); c.clip()
for i in range(10):
    c.rectangle(SX + i * SW / 10, SY, SW / 10, SH)
    c.set_source_rgb(0.16, 0.5, 0.2) if i % 2 else c.set_source_rgb(0.19, 0.56, 0.23); c.fill()
c.set_source_rgba(0, 0, 0, 0.45); c.rectangle(SX, SY, SW, SH); c.fill()
rrect(c, SX + 90, SY + 150, SW - 180, 300, 26); c.set_source_rgba(0.04, 0.04, 0.08, 0.92); c.fill()
text(c, 'FIM DE JOGO', SX + SW / 2, SY + 230, 52, (1, 0.86, 0.2), True, True)
rrect(c, SX + 140, SY + 280, 70, 120, 10); c.set_source_rgb(0.85, 0.1, 0.1); c.fill()
c.rectangle(SX + 140, SY + 310, 70, 30); c.set_source_rgb(0.05, 0.05, 0.05); c.fill(); c.rectangle(SX + 140, SY + 370, 70, 30); c.fill()
text(c, '0  x  4', SX + SW / 2, SY + 380, 110, (1, 1, 1), True, True)
rrect(c, SX + SW - 210, SY + 280, 70, 120, 10); c.set_source_rgb(0.95, 0.95, 0.95); c.fill()
c.restore(); c12.stand(c)
s.write_to_png('public/kit3/cards/tv_ep14_end.png'); print('wrote tv_ep14_end')
