"""Posting nº 18 "O Ar-Condicionado": close-ups drawn in code (no real brands).
conta_ac     the electricity bill on the coffee table: CONTA DE ENERGIA, R$ 890,47, a consumption bar chart with a spike
tecnico_ac   Davi's phone: message from "Técnico do Ar" ("O aparelho congelou por dentro…")
+ flashback scene_marcao_cobertor.png → cards/cobertor_ac.png, ending pacoca_azulejo.png → cards/azulejo_ac.png
usage: python3 tools/cards_ep18.py"""
import cairocffi as cairo, sys
c8 = type(sys)('c8'); _argv = sys.argv; sys.argv = ['x']
exec(open('tools/cards_ep8.py').read().split("\nfor name, f in")[0], c8.__dict__); sys.argv = _argv
W, H, rrect, text, backdrop, phone = c8.W, c8.H, c8.rrect, c8.text, c8.backdrop, c8.phone


def conta():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    c.rectangle(0, 0, W, H); c.set_source_rgb(0.55, 0.36, 0.22); c.fill()                 # wooden table
    c.set_source_rgb(0.5, 0.32, 0.19); c.set_line_width(6)
    for y in range(80, H, 260): c.move_to(0, y); c.line_to(W, y + 40); c.stroke()
    c.save(); c.translate(W / 2, H / 2); c.rotate(-0.04)
    rrect(c, -390, -620, 780, 1240, 14); c.set_source_rgb(0.99, 0.99, 0.97); c.fill_preserve()
    c.set_source_rgb(0.1, 0.1, 0.1); c.set_line_width(6); c.stroke()
    c.rectangle(-390, -620, 780, 150); c.set_source_rgb(0.95, 0.62, 0.1); c.fill()
    text(c, 'CONTA DE ENERGIA', 0, -525, 58, (1, 1, 1), True, True)
    text(c, 'Referência: DEZEMBRO', -330, -400, 38, (0.3, 0.3, 0.3))
    text(c, 'Consumo: 1.284 kWh', -330, -345, 38, (0.3, 0.3, 0.3))
    for i, v in enumerate([80, 90, 85, 100, 95, 330]):                                  # monthly bars, December spikes
        x = -310 + i * 110; col = (0.85, 0.15, 0.15) if i == 5 else (0.55, 0.6, 0.65)
        c.rectangle(x, 150 - v, 70, v); c.set_source_rgb(*col); c.fill()
        text(c, ['JUL', 'AGO', 'SET', 'OUT', 'NOV', 'DEZ'][i], x + 35, 195, 30, (0.3, 0.3, 0.3), False, True)
    text(c, 'TOTAL A PAGAR', 0, 280, 50, (0.2, 0.2, 0.2), True, True)
    text(c, 'R$ 890,47', 0, 440, 118, (0.85, 0.12, 0.12), True, True)
    text(c, 'Vencimento: 10/01', 0, 540, 38, (0.3, 0.3, 0.3), False, True)
    c.restore(); return s


def tecnico():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s); backdrop(c)
    PX, PY, PW_, PH_ = phone(c, (0.93, 0.9, 0.86))
    c.rectangle(PX, PY, PW_, 170); c.set_source_rgb(0.2, 0.45, 0.4); c.fill()
    text(c, 'Técnico do Ar', PX + 60, PY + 110, 52, (1, 1, 1), True)
    y = PY + 240
    rrect(c, PX + 40, y, PW_ - 120, 560, 26); c.set_source_rgb(1, 1, 1); c.fill()
    yy = y + 75
    for line in ['Seu Marcão, abri o aparelho.', 'Congelou por dentro.', 'Tinha GELO no motor.', '', 'Trabalho no Rio há 30 anos,', 'nunca vi isso.']:
        if line: text(c, line, PX + 80, yy, 44, (0.1, 0.1, 0.1), line.startswith('Tinha'))
        yy += 78
    text(c, '09:14', PX + PW_ - 190, y + 530, 32, (0.5, 0.5, 0.5))
    c.restore(); return s


conta().write_to_png('public/kit3/cards/conta_ac.png')
tecnico().write_to_png('public/kit3/cards/tecnico_ac.png')
from PIL import Image
for src, dst in [('scene_marcao_cobertor', 'cobertor_ac'), ('pacoca_azulejo', 'azulejo_ac')]:
    Image.open(f'public/kit3/src/{src}.png').convert('RGB').resize((W, H)).save(f'public/kit3/cards/{dst}.png')
print('wrote conta_ac, tecnico_ac, cobertor_ac, azulejo_ac')
