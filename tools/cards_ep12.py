"""Posting nº 12 "Gatonet": TV close-ups drawn in code (no broadcaster, channel or club logos).
tv_ep12_live  the final on the pirate box: FLA 0 x 0 PAL, 90', PÊNALTI!
tv_ep12_load  the same picture frozen, darkened, a spinner + "CARREGANDO…"
tv_ep12_news  a generic news bulletin: "PLANTÃO" bar, "POLÍCIA DERRUBA REDE DE GATONET NO RIO"
usage: python3 tools/cards_ep12.py"""
import math, cairocffi as cairo
import importlib.util, sys
spec = importlib.util.spec_from_file_location('c8', 'tools/cards_ep8.py'); c8 = importlib.util.module_from_spec(spec)
_argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text = c8.W, c8.H, c8.rrect, c8.text
TX, TY, TW, TH = 40, 560, 1000, 640
SX, SY, SW, SH = TX + 26, TY + 26, TW - 52, TH - 70


def frame(c):
    c.set_source_rgb(0.12, 0.1, 0.09); c.paint()
    rrect(c, TX, TY, TW, TH, 24); c.set_source_rgb(0.03, 0.03, 0.03); c.fill()


def stand(c):
    c.rectangle(TX + TW / 2 - 60, TY + TH, 120, 60); c.set_source_rgb(0.03, 0.03, 0.03); c.fill()
    c.rectangle(TX + TW / 2 - 220, TY + TH + 60, 440, 22); c.fill()
    # the pirate box sitting on the stand, its little blue light on
    rrect(c, TX + TW / 2 + 120, TY + TH + 22, 150, 38, 8); c.set_source_rgb(0.08, 0.08, 0.09); c.fill()
    c.arc(TX + TW / 2 + 250, TY + TH + 41, 5, 0, 2 * math.pi); c.set_source_rgb(0.3, 0.6, 1); c.fill()


def match(c):
    for i in range(10):
        c.rectangle(SX + i * SW / 10, SY, SW / 10, SH)
        c.set_source_rgb(0.16, 0.5, 0.2) if i % 2 else c.set_source_rgb(0.19, 0.56, 0.23); c.fill()
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(5)
    c.rectangle(SX + SW / 2 - 190, SY + SH - 170, 380, 170); c.stroke()
    c.arc(SX + SW / 2, SY + SH - 230, 8, 0, 2 * math.pi); c.fill()
    rrect(c, SX + 30, SY + 26, 400, 70, 12); c.set_source_rgba(0.04, 0.04, 0.08, 0.92); c.fill()
    text(c, 'FLA  0  x  0  PAL', SX + 50, SY + 74, 40, (1, 1, 1), True)
    rrect(c, SX + SW - 190, SY + 26, 160, 70, 12); c.set_source_rgb(0.85, 0.1, 0.1); c.fill()
    text(c, "90'", SX + SW - 110, SY + 74, 40, (1, 1, 1), True, True)
    rrect(c, SX + 120, SY + SH / 2 - 70, SW - 240, 120, 18); c.set_source_rgba(1, 0.85, 0.15, 0.95); c.fill()
    text(c, 'PÊNALTI!', SX + SW / 2, SY + SH / 2 + 20, 76, (0.1, 0.1, 0.1), True, True)


def card(kind):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    frame(c)
    c.rectangle(SX, SY, SW, SH); c.save(); c.clip()
    if kind in ('live', 'load'):
        match(c)
    if kind == 'load':
        c.set_source_rgba(0, 0, 0, 0.6); c.rectangle(SX, SY, SW, SH); c.fill()
        cx, cy = SX + SW / 2, SY + SH / 2 - 30
        for k in range(12):                                    # spinner
            a = 2 * math.pi * k / 12; c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.set_source_rgba(1, 1, 1, 0.25 + 0.75 * k / 11)
            c.move_to(cx + 40 * math.cos(a), cy + 40 * math.sin(a)); c.line_to(cx + 70 * math.cos(a), cy + 70 * math.sin(a)); c.stroke()
        text(c, 'CARREGANDO…', cx, cy + 150, 52, (1, 1, 1), True, True)
    if kind == 'news':
        c.set_source_rgb(0.1, 0.16, 0.32); c.paint()
        for i in range(7):                                     # studio backdrop stripes
            c.rectangle(SX, SY + i * 60, SW, 30); c.set_source_rgba(1, 1, 1, 0.04); c.fill()
        rrect(c, SX + 30, SY + 30, 260, 74, 10); c.set_source_rgb(0.85, 0.08, 0.08); c.fill()
        text(c, 'PLANTÃO', SX + 160, SY + 82, 46, (1, 1, 1), True, True)
        # police tape across the middle, a pile of confiscated boxes
        for k in range(6):
            rrect(c, SX + 330 + k * 85, SY + 250 - (k % 2) * 30, 80, 34, 6); c.set_source_rgb(0.08, 0.08, 0.09); c.fill()
        c.save(); c.translate(SX + SW / 2, SY + 200); c.rotate(-0.08)
        c.rectangle(-SW, -26, 2 * SW, 52); c.set_source_rgb(1, 0.85, 0.1); c.fill()
        for k in range(-12, 13):
            c.move_to(k * 90, -26); c.line_to(k * 90 + 40, -26); c.line_to(k * 90 + 10, 26); c.line_to(k * 90 - 30, 26); c.close_path()
            c.set_source_rgb(0.08, 0.08, 0.08); c.fill()
        c.restore()
        c.rectangle(SX, SY + SH - 170, SW, 170); c.set_source_rgb(0.97, 0.97, 0.97); c.fill()
        c.rectangle(SX, SY + SH - 170, 18, 170); c.set_source_rgb(0.85, 0.08, 0.08); c.fill()
        text(c, 'POLÍCIA DERRUBA REDE', SX + 50, SY + SH - 100, 50, (0.08, 0.08, 0.1), True)
        text(c, 'DE GATONET NO RIO', SX + 50, SY + SH - 40, 50, (0.08, 0.08, 0.1), True)
    c.restore()
    stand(c)
    return s


for k in ('live', 'load', 'news'):
    card(k).write_to_png(f'public/kit3/cards/tv_ep12_{k}.png')
print('wrote tv_ep12_live / load / news')
