"""Posting nº 27 "Visita da Sogra": phone close-up drawn in code (made-up bus company, no real brand).
cancel_vs  Marcão's phone: "PASSAGEM CANCELADA", Juiz de Fora → Rio de Janeiro, passenger DIRCE, cancelled at 02:04
           "pelo app", reembolso R$ 189,90
+ flashback scene_cancela.png (MAHfVS6OHPY) → cards/cancela_vs.png
usage: python3 tools/cards_ep27.py"""
import cairocffi as cairo
import sys
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text, backdrop, phone = c8.W, c8.H, c8.rrect, c8.text, c8.backdrop, c8.phone
INK = (0.12, 0.12, 0.14); GREY = (0.5, 0.5, 0.5); RED = (0.85, 0.15, 0.2)


def cancel():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (1, 1, 1))
    c.rectangle(PX, PY, PW_, 190); c.set_source_rgb(0.1, 0.3, 0.6); c.fill()
    text(c, 'ViaRápida Ônibus', PX + PW_ / 2, PY + 120, 48, (1, 1, 1), True, True)
    rrect(c, PX + 50, PY + 250, PW_ - 100, 130, 24); c.set_source_rgb(1, 0.9, 0.9); c.fill()
    text(c, 'PASSAGEM CANCELADA', PX + PW_ / 2, PY + 335, 50, RED, True, True)
    y = PY + 470
    for lab, val in [('Trecho', 'Juiz de Fora → Rio'), ('Passageira', 'DIRCE'), ('Cancelada em', 'hoje, 02:04 (pelo app)'),
                     ('Reembolso', 'R$ 189,90')]:
        text(c, lab, PX + 60, y, 34, GREY); y += 58
        text(c, val, PX + 60, y, 46, RED if lab == 'Cancelada em' else INK, True); y += 52
        c.set_source_rgb(0.88, 0.88, 0.88); c.rectangle(PX + 60, y, PW_ - 120, 3); c.fill(); y += 60
    c.restore(); return s


cancel().write_to_png('public/kit3/cards/cancel_vs.png')
from PIL import Image
Image.open('public/kit3/src/scene_cancela.png').convert('RGB').resize((944, 1680)).save('public/kit3/cards/cancela_vs.png')
print('wrote cancel_vs, cancela_vs')
