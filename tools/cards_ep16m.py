"""Posting nº 16 "Mensagem da Meia-Noite": phone close-ups of Bia's chat with Rodrigo (generic chat look, no app name/logo).
msg_mm      her 00:00 message "Feliz Ano Novo... saudade de nós" + heart + her cross-eyed selfie (from the flashback) + 2 blue ticks
apagar_mm   the same with the delete menu that only offers "Apagar para mim"
digitando_mm  the same, header "digitando..."
quem_mm     Rodrigo's reply "Quem é?"
usage: python3 tools/cards_ep16m.py"""
import cairocffi as cairo, sys, math
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text, backdrop, phone = c8.W, c8.H, c8.rrect, c8.text, c8.backdrop, c8.phone
from PIL import Image
sel = Image.open('public/kit3/src/scene_bia_selfie.png').convert('RGB').crop((200, 250, 740, 790)).resize((420, 420))
sel.save('/tmp/selfie_mm.png')
SELF = cairo.ImageSurface.create_from_png('/tmp/selfie_mm.png')


def heart(c, x, y, r):
    c.move_to(x, y + r * 0.9)
    c.curve_to(x - r * 1.6, y - r * 0.2, x - r * 0.6, y - r * 1.3, x, y - r * 0.35)
    c.curve_to(x + r * 0.6, y - r * 1.3, x + r * 1.6, y - r * 0.2, x, y + r * 0.9)
    c.set_source_rgb(0.9, 0.15, 0.25); c.fill()


def ticks(c, x, y):
    c.set_source_rgb(0.2, 0.6, 0.95); c.set_line_width(5)
    for dx in (0, 16):
        c.move_to(x + dx, y); c.line_to(x + dx + 9, y + 10); c.line_to(x + dx + 26, y - 10); c.stroke()


def card(status='online', menu=False, reply=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (0.93, 0.9, 0.84))
    c.rectangle(PX, PY, PW_, 210); c.set_source_rgb(0.07, 0.45, 0.38); c.fill()
    text(c, 'Rodrigo', PX + 60, PY + 120, 62, (1, 1, 1), True)
    text(c, status, PX + 60, PY + 180, 36, (0.85, 0.95, 0.9))
    # her bubble (right)
    bx, by, bw = PX + 150, PY + 270, PW_ - 190
    rrect(c, bx, by, bw, 620, 28); c.set_source_rgb(0.86, 0.97, 0.78); c.fill()
    c.save(); c.translate(bx + (bw - 420) / 2, by + 30); c.set_source_surface(SELF, 0, 0); c.paint(); c.restore()
    text(c, 'Feliz Ano Novo...', bx + 40, by + 510, 46, (0.1, 0.1, 0.1))
    text(c, 'saudade de nós', bx + 40, by + 570, 46, (0.1, 0.1, 0.1)); heart(c, bx + 445, by + 555, 22)
    text(c, '00:00', bx + bw - 190, by + 600, 30, (0.4, 0.4, 0.4)); ticks(c, bx + bw - 80, by + 592)
    if reply:
        rrect(c, PX + 40, by + 670, 330, 130, 28); c.set_source_rgb(1, 1, 1); c.fill()
        text(c, 'Quem é?', PX + 80, by + 755, 54, (0.1, 0.1, 0.1), True)
    if menu:
        c.rectangle(PX, PY, PW_, PH_); c.set_source_rgba(0, 0, 0, 0.45); c.fill()
        rrect(c, PX + 70, PY + PH_ - 520, PW_ - 140, 400, 30); c.set_source_rgb(1, 1, 1); c.fill()
        text(c, 'Apagar mensagem?', PX + 120, PY + PH_ - 420, 50, (0.1, 0.1, 0.1), True)
        text(c, 'Apagar para mim', PX + 120, PY + PH_ - 300, 46, (0.07, 0.45, 0.38), True)
        text(c, 'Cancelar', PX + 120, PY + PH_ - 200, 46, (0.07, 0.45, 0.38), True)
    c.restore(); return s


card().write_to_png('public/kit3/cards/msg_mm.png')
card(menu=True).write_to_png('public/kit3/cards/apagar_mm.png')
card('digitando...').write_to_png('public/kit3/cards/digitando_mm.png')
card('online', reply=True).write_to_png('public/kit3/cards/quem_mm.png')
im = Image.open('public/kit3/src/scene_bia_selfie.png').convert('RGB').resize((W, H)); im.save('public/kit3/cards/selfie_mm.png')
print('wrote msg_mm, apagar_mm, digitando_mm, quem_mm, selfie_mm')
