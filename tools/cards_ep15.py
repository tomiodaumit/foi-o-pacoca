"""Posting nº 15 "Tio Jorge no Grupo": phone close-ups drawn in code (generic chat look, no real app names or logos).
chat_ep15_golpe  the family group: "Jorge" asks everyone for a Pix ("Primo, me empresta 2 mil...")
chat_ep15_escreve the "Jorge" scammer's polished New Year message under the real Jorge's typo-filled one from yesterday
chat_ep15_removido the group after the scammer made himself admin: "Jorge removeu Jorge"
chat_ep15_neide  same group, later: Neide's Pix receipt R$ 1.500,00 to a stranger's name + "Pix feito, Jorginho!"
usage: python3 tools/cards_ep15.py"""
import cairocffi as cairo
import sys
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text, backdrop, phone = c8.W, c8.H, c8.rrect, c8.text, c8.backdrop, c8.phone


def chat(msgs):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (0.93, 0.9, 0.84))
    c.rectangle(PX, PY, PW_, 210); c.set_source_rgb(0.07, 0.45, 0.38); c.fill()
    text(c, 'Família Unida', PX + 60, PY + 120, 62, (1, 1, 1), True)
    text(c, 'Dirce, Neide, Cláudia, Marcão, Bia, Davi...', PX + 60, PY + 180, 34, (0.85, 0.95, 0.9))
    y = PY + 270
    for who, col, lines, kind in msgs:
        h = 70 + 62 * len(lines) + (150 if kind == 'pix' else 0)
        rrect(c, PX + 40, y, PW_ - 80, h, 28); c.set_source_rgb(1, 1, 1); c.fill()
        text(c, who, PX + 80, y + 58, 38, col, True)
        yy = y + 120
        if kind == 'sys':
            c.set_source_rgb(0.93, 0.9, 0.84); rrect(c, PX + 40, y, PW_ - 80, h, 28); c.fill()
            rrect(c, PX + 70, y + 15, PW_ - 140, h - 30, 24); c.set_source_rgb(0.85, 0.93, 0.98); c.fill()
            yy = y + 75
            for ln in lines:
                text(c, ln, PX + PW_ / 2, yy, 38, (0.25, 0.3, 0.35), True, True); yy += 58
            y += h + 40; continue
        if kind == 'pix':
            rrect(c, PX + 70, y + 80, PW_ - 140, 130, 20); c.set_source_rgb(0.9, 0.97, 0.94); c.fill()
            text(c, 'Pix enviado  R$ 1.500,00', PX + 100, y + 135, 40, (0.07, 0.45, 0.38), True)
            text(c, 'para: WELLINGTON R. S.', PX + 100, y + 190, 36, (0.3, 0.3, 0.3))
            yy = y + 270
        for ln in lines:
            text(c, ln, PX + 80, yy, 44, (0.1, 0.1, 0.1)); yy += 62
        y += h + 40
    c.restore(); return s


golpe = [('Jorge', (0.75, 0.25, 0.2), ['Primo, me empresta 2 mil?', 'É urgente, depois te explico', 'Pix nesse nome aqui'], 'msg')]
chat(golpe).write_to_png('public/kit3/cards/chat_ep15_golpe.png')
chat(golpe + [('Neide', (0.55, 0.2, 0.6), ['Pix feito, Jorginho!', 'Depois me paga, viu?'], 'pix')]).write_to_png('public/kit3/cards/chat_ep15_neide.png')
chat([('Jorge (ontem)', (0.75, 0.25, 0.2), ['fliz natau familha kkkk', 'cade a cerveja'], 'msg'),
      ('Jorge (agora)', (0.75, 0.25, 0.2), ['Prezados familiares, desejo', 'a todos um próspero 2027,', 'repleto de paz e saúde.', 'Atenciosamente, Jorge.'], 'msg')]
     ).write_to_png('public/kit3/cards/chat_ep15_escreve.png')
chat(golpe + [('', (0, 0, 0), ['Jorge agora é administrador', 'Jorge removeu Jorge'], 'sys')]).write_to_png('public/kit3/cards/chat_ep15_removido.png')
from PIL import Image
im = Image.open('public/kit3/src/scene_jorge_codigo.png').convert('RGB').resize((W, H)); im.save('public/kit3/cards/codigo_ep15.png')
print('wrote chat_ep15_golpe, chat_ep15_neide, codigo_ep15')
