"""Ep. 5 "Caiu a Luz no Fla-Flu": TV close-up of the penalty (no broadcaster or club logos, generic scoreboard).
usage: python3 tools/cards_ep5.py -> public/kit3/cards/tv_ep5.png, tv_ep5_off.png (same TV, screen dead)"""
import math, cairocffi as cairo
import importlib.util
spec = importlib.util.spec_from_file_location('c8', 'tools/cards_ep8.py'); c8 = importlib.util.module_from_spec(spec)
import sys; _argv = sys.argv; sys.argv = ['x']
src = open('tools/cards_ep8.py').read().split("\nfor name, f in")[0]; exec(src, c8.__dict__); sys.argv = _argv
W, H, rrect, text = c8.W, c8.H, c8.rrect, c8.text


def tv(on=True):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgb(0.12, 0.1, 0.09); c.paint()
    TX, TY, TW, TH = 40, 560, 1000, 640
    rrect(c, TX, TY, TW, TH, 24); c.set_source_rgb(0.03, 0.03, 0.03); c.fill()
    SX, SY, SW, SH = TX + 26, TY + 26, TW - 52, TH - 70
    c.rectangle(SX, SY, SW, SH); c.save(); c.clip()
    if on:
        for i in range(10):
            c.rectangle(SX + i * SW / 10, SY, SW / 10, SH)
            c.set_source_rgb(0.16, 0.5, 0.2) if i % 2 else c.set_source_rgb(0.19, 0.56, 0.23); c.fill()
        c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(5)
        c.rectangle(SX + SW / 2 - 190, SY + SH - 170, 380, 170); c.stroke()          # penalty box
        c.arc(SX + SW / 2, SY + SH - 230, 8, 0, 2 * math.pi); c.fill()                # penalty spot
        rrect(c, SX + 30, SY + 26, 400, 70, 12); c.set_source_rgba(0.04, 0.04, 0.08, 0.92); c.fill()
        text(c, 'FLA  1  x  1  FLU', SX + 50, SY + 74, 40, (1, 1, 1), True)
        rrect(c, SX + SW - 190, SY + 26, 160, 70, 12); c.set_source_rgb(0.85, 0.1, 0.1); c.fill()
        text(c, "90+4'", SX + SW - 110, SY + 74, 40, (1, 1, 1), True, True)
        rrect(c, SX + 120, SY + SH / 2 - 70, SW - 240, 120, 18); c.set_source_rgba(1, 0.85, 0.15, 0.95); c.fill()
        text(c, 'PÊNALTI!', SX + SW / 2, SY + SH / 2 + 20, 76, (0.1, 0.1, 0.1), True, True)
    else:
        c.set_source_rgb(0.02, 0.02, 0.03); c.paint()
    c.restore()
    c.rectangle(TX + TW / 2 - 60, TY + TH, 120, 60); c.set_source_rgb(0.03, 0.03, 0.03); c.fill()
    c.rectangle(TX + TW / 2 - 220, TY + TH + 60, 440, 22); c.fill()
    return s


tv(True).write_to_png('public/kit3/cards/tv_ep5.png'); tv(False).write_to_png('public/kit3/cards/tv_ep5_off.png')
print('wrote tv_ep5.png, tv_ep5_off.png')
