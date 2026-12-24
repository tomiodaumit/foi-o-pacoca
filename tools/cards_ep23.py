"""Posting nº 23 "IPTU Chegou": phone close-ups drawn in code (generic chat/bank look, no real app names or logos).
boleto_ip  the "prefeitura" chat on Marcão's phone: fake IPTU bill, "RIO DE JANERO", 90% off only today, R$ 200,00
pix_ip     the Pix receipt: R$ 200,00 para WELLINGTON R. S. (the scammer from nº 15)
msg_ip     the same chat, later: "Obrigado, primo! Tem desconto no IPVA também ;)"
+ flashback scene_carne_mesa.png → cards/carne_ip.png
usage: python3 tools/cards_ep23.py"""
import cairocffi as cairo
import sys
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text, backdrop, phone = c8.W, c8.H, c8.rrect, c8.text, c8.backdrop, c8.phone
INK = (0.12, 0.12, 0.14); GREY = (0.5, 0.5, 0.5); RED = (0.82, 0.1, 0.1)


def header(c, PX, PY, PW_):
    c.rectangle(PX, PY, PW_, 210); c.set_source_rgb(0.07, 0.45, 0.38); c.fill()
    c.arc(PX + 100, PY + 115, 52, 0, 6.3); c.set_source_rgb(0.95, 0.85, 0.3); c.fill()          # the "brasão"
    c.set_source_rgb(0.15, 0.3, 0.6); c.move_to(PX + 100, PY + 78); c.line_to(PX + 132, PY + 98); c.line_to(PX + 124, PY + 150)
    c.line_to(PX + 76, PY + 150); c.line_to(PX + 68, PY + 98); c.close_path(); c.fill()
    text(c, 'Prefeitura do Rio ✔', PX + 175, PY + 110, 50, (1, 1, 1), True)
    text(c, 'online', PX + 175, PY + 165, 34, (0.85, 0.95, 0.9))


def bubble(c, x, y, w, lines, bg=(1, 1, 1), hour='09:12'):
    h = 50 + sum(l[1] + 22 for l in lines) + 40
    rrect(c, x, y, w, h, 26); c.set_source_rgb(*bg); c.fill()
    yy = y + 40
    for t, sz, col, bold in lines:
        yy += sz; text(c, t, x + 36, yy, sz, col, bold); yy += 22
    text(c, hour, x + w - 120, y + h - 22, 28, GREY)
    return y + h + 30


def boleto():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (0.93, 0.9, 0.84)); header(c, PX, PY, PW_)
    y = PY + 260; x = PX + 40; w = PW_ - 80
    y = bubble(c, x, y, w, [('Olá, contribuinte!', 40, INK, True),
                            ('Seu IPTU 2027 tem 90% DE', 38, INK, False), ('DESCONTO pagando SÓ HOJE.', 38, INK, True)])
    # the "boleto"
    bh = 560; rrect(c, x, y, w, bh, 26); c.set_source_rgb(1, 1, 1); c.fill()
    c.rectangle(x + 30, y + 30, w - 60, 90); c.set_source_rgb(0.15, 0.3, 0.6); c.fill()
    text(c, 'PREFEITURA DO RIO DE JANERO', x + w / 2, y + 90, 36, (1, 1, 1), True, True)
    text(c, 'IPTU 2027 · COTA ÚNICA', x + 40, y + 180, 38, INK, True)
    text(c, 'Valor original:', x + 40, y + 250, 34, GREY); text(c, 'R$ 2.000,00', x + 320, y + 250, 34, GREY)
    c.set_source_rgb(*GREY); c.rectangle(x + 320, y + 238, 200, 4); c.fill()
    text(c, 'DESCONTO 90%', x + 40, y + 320, 40, RED, True)
    text(c, 'R$ 200,00', x + 40, y + 410, 76, INK, True)
    text(c, 'Chave Pix: iptu.rio.oficial@gmail.com', x + 40, y + 480, 30, (0.15, 0.35, 0.7))
    text(c, 'Pague em até 15 minutos!!!', x + 40, y + 530, 30, RED, True)
    c.restore(); return s


def pix():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (1, 1, 1))
    c.rectangle(PX, PY, PW_, 520); c.set_source_rgb(0.15, 0.25, 0.55); c.fill()
    c.arc(PX + PW_ / 2, PY + 200, 85, 0, 6.3); c.set_source_rgb(0.3, 0.8, 0.45); c.fill()
    c.set_source_rgb(1, 1, 1); c.set_line_width(18); c.move_to(PX + PW_ / 2 - 40, PY + 200); c.line_to(PX + PW_ / 2 - 8, PY + 235)
    c.line_to(PX + PW_ / 2 + 45, PY + 165); c.stroke()
    text(c, 'Pix enviado!', PX + PW_ / 2, PY + 380, 62, (1, 1, 1), True, True)
    text(c, 'R$ 200,00', PX + PW_ / 2, PY + 470, 56, (1, 1, 1), True, True)
    y = PY + 620
    for lab, val, col in [('Para', 'WELLINGTON R. S.', RED), ('Chave', 'iptu.rio.oficial@gmail.com', INK),
                          ('Instituição', 'BANCO NOVO DIGITAL', INK), ('Data', 'hoje, 09:14', INK),
                          ('Descrição', 'iptu prefeitura oficial', INK)]:
        text(c, lab, PX + 60, y, 34, GREY); y += 58
        text(c, val, PX + 60, y, 46 if lab == 'Para' else 38, col, True); y += 52
        c.set_source_rgb(0.88, 0.88, 0.88); c.rectangle(PX + 60, y, PW_ - 120, 3); c.fill(); y += 60
    c.restore(); return s


def msg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (0.93, 0.9, 0.84)); header(c, PX, PY, PW_)
    x = PX + 40; w = PW_ - 80; y = PY + 260
    y = bubble(c, x, y, w, [('Pix recebido! Obrigado pela', 36, GREY, False), ('pontualidade, contribuinte.', 36, GREY, False)], hour='09:15')
    y = bubble(c, PX + 160, y, w - 120, [('moço, devolve meu dinheiro', 38, INK, False), ('por favor', 38, INK, False)],
               bg=(0.85, 0.97, 0.8), hour='12:40')
    y = bubble(c, x, y, w, [('Obrigado, primo!', 46, INK, True), ('Tem desconto no IPVA também ;)', 38, INK, False)], hour='12:41')
    c.restore(); return s


for name, f in [('boleto_ip', boleto), ('pix_ip', pix), ('msg_ip', msg)]:
    f().write_to_png(f'public/kit3/cards/{name}.png')
from PIL import Image
Image.open('public/kit3/src/scene_carne_mesa.png').convert('RGB').resize((944, 1680)).save('public/kit3/cards/carne_ip.png')
print('wrote boleto_ip, pix_ip, msg_ip, carne_ip')
