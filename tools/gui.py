# Rysuje tla menu (1 piksel = 1 piksel interfejsu gry) i logo nad oknem.
import os
from PIL import Image, ImageDraw
OUT = 'src/assets/zadyma/textures/font/'
K = (18, 6, 7, 255)          # obrys
mix = lambda a, b, t: tuple(round(x + (y - x) * t) for x, y in zip(a, b)) + (255,)
def tlo(rows, cols):
    h = 114 + rows * 18
    im = Image.new('RGBA', (176, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); px = im.load()
    for y in range(h):                                   # rama: czerwien przechodzi w pomarancz jak litery logo
        c = mix((226, 22, 18), (255, 106, 26), y / h)
        for x in range(176): px[x, y] = c
    d.rectangle((0, 0, 175, h - 1), outline=K)
    d.line((1, 1, 174, 1), fill=(255, 96, 72, 255)); d.line((1, 1, 1, h - 2), fill=(255, 84, 56, 255))
    d.line((1, h - 2, 174, h - 2), fill=(120, 14, 10, 255)); d.line((174, 1, 174, h - 2), fill=(120, 14, 10, 255))
    for x, y in ((0, 0), (175, 0), (0, h - 1), (175, h - 1)): px[x, y] = (0, 0, 0, 0)
    for x, y in ((1, 1), (174, 1), (1, h - 2), (174, h - 2)): px[x, y] = K
    # naglowek
    for y in range(4, 15):
        for x in range(4, 172): px[x, y] = mix((120, 10, 12), (74, 6, 10), (y - 4) / 10)
    d.rectangle((3, 3, 172, 15), outline=K)
    # wnetrze
    def panel(y0, y1):
        for y in range(y0, y1 + 1):
            for x in range(3, 173): px[x, y] = mix((40, 24, 27), (28, 17, 20), (y - y0) / max(1, y1 - y0))
        d.rectangle((3, y0, 172, y1), outline=K)
    def slot(x, y, jasny=False):
        d.rectangle((x, y, x + 17, y + 17), fill=(16, 9, 11, 255))
        d.line((x, y, x + 17, y), fill=(8, 4, 5, 255)); d.line((x, y, x, y + 17), fill=(8, 4, 5, 255))
        e = (112, 30, 30, 255) if jasny else (66, 38, 42, 255)
        d.line((x + 1, y + 17, x + 17, y + 17), fill=e); d.line((x + 17, y + 1, x + 17, y + 17), fill=e)
    panel(16, 17 + rows * 18 + 1)
    inner = range(9) if cols == 9 else range(1, 8)
    for r in range(rows) if cols == 9 else range(1, rows - 1):
        for c in inner: slot(7 + c * 18, 17 + r * 18, True)
    top = 17 + rows * 18 + 6
    panel(top, h - 4)
    inv = rows * 18 + 31 - 1
    for r in range(3):
        for c in range(9): slot(7 + c * 18, inv + r * 18)
    for c in range(9): slot(7 + c * 18, inv + 58)
    if cols != 9:                                         # piksele jak na literach .GG
        for x, y, s in ((8, 22, 3), (13, 27, 2), (9, 30, 1), (162, 23, 2), (166, 28, 3), (161, 31, 1)):
            for yy in (y, 16 + rows * 18 - (y - 17) - s + 1): d.rectangle((x, yy, x + s - 1, yy + s - 1), fill=(150, 26, 22, 255))
    return im
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, rows, cols in (('menu5', 5, 7), ('menu6', 6, 7), ('skrzynia5', 5, 9)): tlo(rows, cols).save(OUT + name + '.png', optimize=True)
    logo = Image.open('tools/logo.png').convert('RGBA').resize((512, 86), Image.LANCZOS)
    c = Image.new('RGBA', (512, 120), (0, 0, 0, 0)); c.paste(logo, (0, 1)); c.save(OUT + 'logo_menu.png', optimize=True)
