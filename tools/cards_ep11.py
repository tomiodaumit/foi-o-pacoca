"""Ep. 11 "Só Descansando os Olhos": TV close-ups of the final (kick-off and full time) and the wall clock 90 minutes
later. No broadcaster or club logos; same TV as Ep. 5.
usage: python3 tools/cards_ep11.py -> public/kit3/cards/tv_ep11_live.png, tv_ep11_end.png, clock_ep11.png"""
import math, sys, cairocffi as cairo
_argv = sys.argv; sys.argv = ['x']
c8 = {}; exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8); sys.argv = _argv
W, H, rrect, text = c8['W'], c8['H'], c8['rrect'], c8['text']


def tv(score, corner, banner, banner_rgb):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgb(0.12, 0.1, 0.09); c.paint()
    TX, TY, TW, TH = 40, 560, 1000, 640
    rrect(c, TX, TY, TW, TH, 24); c.set_source_rgb(0.03, 0.03, 0.03); c.fill()
    SX, SY, SW, SH = TX + 26, TY + 26, TW - 52, TH - 70
    c.rectangle(SX, SY, SW, SH); c.save(); c.clip()
    for i in range(10):
        c.rectangle(SX + i * SW / 10, SY, SW / 10, SH)
        c.set_source_rgb(0.16, 0.5, 0.2) if i % 2 else c.set_source_rgb(0.19, 0.56, 0.23); c.fill()
    c.set_source_rgba(1, 1, 1, 0.55); c.set_line_width(5)
    c.arc(SX + SW / 2, SY + SH / 2 + 40, 110, 0, 2 * math.pi); c.stroke()             # centre circle
    c.move_to(SX + SW / 2, SY); c.line_to(SX + SW / 2, SY + SH); c.stroke()
    rrect(c, SX + 30, SY + 26, 420, 70, 12); c.set_source_rgba(0.04, 0.04, 0.08, 0.92); c.fill()
    text(c, score, SX + 50, SY + 74, 40, (1, 1, 1), True)
    rrect(c, SX + SW - 210, SY + 26, 180, 70, 12); c.set_source_rgb(0.85, 0.1, 0.1); c.fill()
    text(c, corner, SX + SW - 120, SY + 74, 38, (1, 1, 1), True, True)
    rrect(c, SX + 100, SY + SH / 2 - 70, SW - 200, 120, 18); c.set_source_rgba(*banner_rgb, 0.95); c.fill()
    text(c, banner, SX + SW / 2, SY + SH / 2 + 18, 64, (0.1, 0.1, 0.1), True, True)
    c.restore()
    c.rectangle(TX + TW / 2 - 60, TY + TH, 120, 60); c.set_source_rgb(0.03, 0.03, 0.03); c.fill()
    c.rectangle(TX + TW / 2 - 220, TY + TH + 60, 440, 22); c.fill()
    return s


def clock(hh, mm):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.set_source_rgb(0.93, 0.80, 0.36); c.paint()                                        # the living-room's yellow wall
    cx, cy, R = W / 2, H / 2, 380
    c.arc(cx + 10, cy + 14, R + 30, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
    c.arc(cx, cy, R + 30, 0, 2 * math.pi); c.set_source_rgb(0.45, 0.28, 0.14); c.fill()  # wooden rim
    c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source_rgb(0.98, 0.96, 0.9); c.fill()
    c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(8)
    c.arc(cx, cy, R + 30, 0, 2 * math.pi); c.stroke()
    for i in range(12):
        a = i * math.pi / 6; r0 = R - (60 if i % 3 == 0 else 35)
        c.set_line_width(14 if i % 3 == 0 else 7)
        c.move_to(cx + r0 * math.sin(a), cy - r0 * math.cos(a)); c.line_to(cx + (R - 12) * math.sin(a), cy - (R - 12) * math.cos(a)); c.stroke()
    for n, i in ((12, 0), (3, 3), (6, 6), (9, 9)):
        a = i * math.pi / 6; text(c, str(n), cx + (R - 115) * math.sin(a), cy - (R - 115) * math.cos(a) + 24, 66, (0.1, 0.1, 0.1), True, True)
    ah = (hh % 12 + mm / 60) * math.pi / 6; am = mm * math.pi / 30
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_width(22); c.move_to(cx, cy); c.line_to(cx + 200 * math.sin(ah), cy - 200 * math.cos(ah)); c.stroke()
    c.set_line_width(14); c.move_to(cx, cy); c.line_to(cx + 300 * math.sin(am), cy - 300 * math.cos(am)); c.stroke()
    c.arc(cx, cy, 22, 0, 2 * math.pi); c.fill()
    return s


tv('FLA  0  x  0  PAL', "02'", 'FINAL!', (1, 0.85, 0.15)).write_to_png('public/kit3/cards/tv_ep11_live.png')
tv('FLA  3  x  2  PAL', 'FIM', 'FIM DE JOGO', (1, 1, 1)).write_to_png('public/kit3/cards/tv_ep11_end.png')
clock(10, 50).write_to_png('public/kit3/cards/clock_ep11.png')
print('wrote tv_ep11_live, tv_ep11_end, clock_ep11')
