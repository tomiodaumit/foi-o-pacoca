"""Posting nº 13 "Bolão": close-ups drawn in code (no real lottery, broadcaster or app names/logos; the betting app
is the fictional "BetZão" from Ep. 8).
tv_ep13_draw  the TV: "SORTEIO DA VIRADA" with six numbered balls 04 11 19 23 37 52
bet_ep13      Davi's phone: BetZão history, R$ 500,00 apostados, "Você perdeu" x5 in ten minutes, saldo R$ 0,00
usage: python3 tools/cards_ep13.py"""
import math, cairocffi as cairo
import importlib.util, sys
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
c12 = type(sys)('c12'); exec(open('tools/cards_ep12.py').read().split("\nfor k in")[0], c12.__dict__)
W, H, rrect, text, backdrop, phone = c8.W, c8.H, c8.rrect, c8.text, c8.backdrop, c8.phone
SX, SY, SW, SH = c12.SX, c12.SY, c12.SW, c12.SH


def draw():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c12.frame(c)
    c.rectangle(SX, SY, SW, SH); c.save(); c.clip()
    g = cairo.RadialGradient(SX + SW / 2, SY + SH / 2, 50, SX + SW / 2, SY + SH / 2, SW * 0.7)
    g.add_color_stop_rgb(0, 0.15, 0.35, 0.75); g.add_color_stop_rgb(1, 0.04, 0.08, 0.25); c.set_source(g); c.paint()
    for k in range(40):                                        # confetti sparkle
        x = SX + (k * 137) % SW; y = SY + (k * 89) % SH
        c.arc(x, y, 4 + k % 3, 0, 2 * math.pi); c.set_source_rgba(1, 0.85, 0.2, 0.5); c.fill()
    text(c, 'SORTEIO DA VIRADA', SX + SW / 2, SY + 120, 64, (1, 0.86, 0.2), True, True)
    nums = ['04', '11', '19', '23', '37', '52']
    for i, n in enumerate(nums):
        cx = SX + 95 + i * (SW - 190) / 5; cy = SY + SH / 2 + 30
        c.arc(cx + 6, cy + 8, 66, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, 0.35); c.fill()
        b = cairo.RadialGradient(cx - 20, cy - 25, 8, cx, cy, 70); b.add_color_stop_rgb(0, 1, 1, 1); b.add_color_stop_rgb(1, 0.82, 0.84, 0.9)
        c.arc(cx, cy, 66, 0, 2 * math.pi); c.set_source(b); c.fill()
        text(c, n, cx, cy + 22, 60, (0.08, 0.15, 0.45), True, True)
    text(c, 'AO VIVO', SX + SW - 150, SY + SH - 40, 38, (1, 0.3, 0.3), True, True)
    c.restore(); c12.stand(c)
    return s


def bet():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (0.08, 0.1, 0.16))
    c.rectangle(PX, PY, PW_, 220); c.set_source_rgb(0.2, 0.75, 0.3); c.fill()
    text(c, 'BetZão', PX + 60, PY + 150, 72, (1, 1, 1), True)
    text(c, 'Saldo: R$ 0,00', PX + PW_ - 60 - 380, PY + 150, 44, (1, 1, 1), True)
    text(c, 'Depósito: R$ 500,00', PX + 60, PY + 330, 48, (0.85, 0.9, 1), True)
    rows = [('21:02', 'Roleta', 'R$ 100,00'), ('21:04', 'Tigre da sorte', 'R$ 150,00'), ('21:06', 'Roleta', 'R$ 100,00'),
            ('21:09', 'Crash', 'R$ 100,00'), ('21:11', 'Tigre da sorte', 'R$ 50,00')]
    y = PY + 420
    for t, game, val in rows:
        rrect(c, PX + 40, y, PW_ - 80, 190, 30); c.set_source_rgb(0.16, 0.18, 0.26); c.fill()
        text(c, t + '  ·  ' + game, PX + 80, y + 70, 38, (0.75, 0.78, 0.85))
        text(c, 'Você perdeu', PX + 80, y + 140, 46, (1, 0.35, 0.35), True)
        text(c, '- ' + val, PX + PW_ - 80 - 270, y + 140, 46, (1, 0.35, 0.35), True)
        y += 215
    text(c, 'Quase! Tente de novo 🍀'.replace(' 🍀', ''), PX + PW_ / 2, y + 90, 50, (1, 0.86, 0.2), True, True)
    c.restore(); return s


draw().write_to_png('public/kit3/cards/tv_ep13_draw.png')
bet().write_to_png('public/kit3/cards/bet_ep13.png')
print('wrote tv_ep13_draw, bet_ep13')
