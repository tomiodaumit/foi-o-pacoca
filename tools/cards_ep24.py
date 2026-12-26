"""Posting nº 24 "Volta ao Trabalho": phone close-ups drawn in code (generic video-call look, no real app names or logos).
chat1_vt  meeting chat: "Chefe: Melhoras, Bia! Que quarto bonito. Tem até piscina?"
grid_vt   the call grid: 5 coworkers + Bia's tile (her on the laje with the caipirinha) "Bia (você) · câmera ligada"
chat2_vt  meeting chat: "Bia, amanhã às 8h no RH. Traz o atestado. E a receita da caipirinha."
+ flashback scene_protetor.png → cards/protetor_vt.png
usage: python3 tools/cards_ep24.py (needs the bia2w 40 frames from whole_puppet.py)"""
import cairocffi as cairo
import sys
import numpy as np
from PIL import Image
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text, backdrop, phone = c8.W, c8.H, c8.rrect, c8.text, c8.backdrop, c8.phone
DARK = (0.13, 0.14, 0.17); PANEL = (0.2, 0.21, 0.25); WHITE = (1, 1, 1); GREY = (0.65, 0.66, 0.7); RED = (0.9, 0.2, 0.2)


def top(c, PX, PY, PW_):
    c.rectangle(PX, PY, PW_, 170); c.set_source_rgb(*PANEL); c.fill()
    text(c, 'Reunião · Planejamento 2027', PX + 50, PY + 95, 40, WHITE, True)
    c.arc(PX + 62, PY + 135, 10, 0, 6.3); c.set_source_rgb(*RED); c.fill()
    text(c, 'gravando · 7 participantes', PX + 85, PY + 147, 30, GREY)


def chat(msgs):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, DARK); top(c, PX, PY, PW_)
    text(c, 'Chat da reunião', PX + 50, PY + 250, 40, GREY, True)
    y = PY + 300
    for who, col, lines, hour in msgs:
        h = 90 + 58 * len(lines)
        rrect(c, PX + 40, y, PW_ - 80, h, 24); c.set_source_rgb(*PANEL); c.fill()
        text(c, who, PX + 75, y + 55, 34, col, True); text(c, hour, PX + PW_ - 170, y + 55, 28, GREY)
        yy = y + 115
        for ln in lines:
            text(c, ln, PX + 75, yy, 38, WHITE); yy += 58
        y += h + 30
    c.restore(); return s


def grid():
    # Bia's tile: the laje set with her sitting on her chair (pose 40), as the phone on the water tank films her
    laje = Image.open('public/kit3/src/set_laje.png').convert('RGB').resize((944, 1680))
    bia = Image.open('public/kit2/talk_bia2w3f40_sad_X.png').convert('RGBA')
    bh = 760; bia = bia.resize((int(bia.width * bh / bia.height), bh))
    laje.paste(bia, (472 - bia.width // 2, 1560 - bh), bia)
    laje.crop((40, 640, 904, 1640)).resize((560, 648)).save('/tmp/bia_tile.png')
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, DARK); top(c, PX, PY, PW_)
    tw = (PW_ - 90) / 2; th = 230; y0 = PY + 200
    people = [('Chefe', (0.35, 0.45, 0.7)), ('Renata RH', (0.6, 0.4, 0.55)), ('Carlos', (0.4, 0.55, 0.45)),
              ('Juliana', (0.65, 0.5, 0.35)), ('Pedro', (0.45, 0.45, 0.5))]
    for i, (n, col) in enumerate(people):
        x = PX + 30 + (i % 2) * (tw + 30); y = y0 + (i // 2) * (th + 24)
        rrect(c, x, y, tw, th, 20); c.set_source_rgb(*PANEL); c.fill()
        c.set_source_rgb(*col); c.arc(x + tw / 2, y + 92, 46, 0, 6.3); c.fill()
        c.arc(x + tw / 2, y + 230, 86, 3.6, 5.8); c.fill()
        text(c, n, x + 18, y + th - 18, 28, WHITE, True)
    # Bia's tile, big, at the bottom right of the grid
    x = PX + 30 + tw + 30; y = y0 + 2 * (th + 24)
    big = cairo.ImageSurface.create_from_png('/tmp/bia_tile.png')
    bw, bh2 = PW_ - 60, th * 2 + 24 + 200
    x = PX + 30; y = y0 + 2 * (th + 24) + th + 24 - th - 24 + th + 24
    y = y0 + 3 * (th + 24) - (th + 24) + th + 24
    y = PY + 200 + 3 * (th + 24) - (th + 24)
    rrect(c, x, y, bw, bh2, 20); c.save(); c.clip()
    c.translate(x, y); c.scale(bw / 560, bh2 / 648); c.set_source_surface(big, 0, 0); c.paint(); c.restore()
    c.set_source_rgb(0.3, 0.85, 0.4); c.set_line_width(8); rrect(c, x, y, bw, bh2, 20); c.stroke()
    rrect(c, x + 16, y + bh2 - 70, 520, 54, 14); c.set_source_rgba(0, 0, 0, 0.6); c.fill()
    text(c, 'Bia (você) · câmera ligada', x + 32, y + bh2 - 32, 32, WHITE, True)
    c.restore(); return s


chat(([('Chefe', (0.55, 0.7, 1.0), ['Melhoras, Bia!', 'Que quarto bonito.', 'Tem até piscina?'], '09:07')])).write_to_png('public/kit3/cards/chat1_vt.png')
grid().write_to_png('public/kit3/cards/grid_vt.png')
chat([('Chefe', (0.55, 0.7, 1.0), ['Melhoras, Bia!', 'Que quarto bonito.', 'Tem até piscina?'], '09:07'),
      ('Renata RH', (1.0, 0.6, 0.8), ['kkkkkkkkk'], '09:09'),
      ('Chefe', (0.55, 0.7, 1.0), ['Bia, amanhã às 8h no RH.', 'Traz o atestado.', 'E a receita da caipirinha.'], '09:11')]).write_to_png('public/kit3/cards/chat2_vt.png')
Image.open('public/kit3/src/scene_protetor.png').convert('RGB').resize((944, 1680)).save('public/kit3/cards/protetor_vt.png')
print('wrote chat1_vt, grid_vt, chat2_vt, protetor_vt')
