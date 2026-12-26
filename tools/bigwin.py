# Ikona Big Wina 16x16: zlota gwiazda z promieniami. Uruchamia ja build.py.
import json, math, os
from PIL import Image
def star():
    n = 16; im = Image.new('RGBA', (n, n), (0, 0, 0, 0)); c = 7.5
    def inside(x, y, big, small):
        dx, dy = x - c, y - c - .5; a = (math.atan2(dx, -dy) % (2 * math.pi / 5)) - math.pi / 5; d = math.hypot(dx, dy); k = abs(a) / (math.pi / 5)
        # odleglosc krawedzi na odcinku miedzy ramieniem (k=1) a wcieciem (k=0)
        p, q = (small, 0), (big * math.cos(math.pi / 5), big * math.sin(math.pi / 5)); t = math.tan(abs(a)); ex, ey = q[0] - p[0], q[1] - p[1]
        s = p[0] * t / (ey - ex * t) if ey - ex * t else 0; return d <= math.hypot(p[0] + ex * s, ey * s)
    for y in range(n):
        for x in range(n):
            if inside(x, y, 6.9, 3.4):
                f = min(1, max(0, (x + y) / 30)); r, g, b = (255, round(246 - 110 * f), round(150 - 150 * f)); im.putpixel((x, y), (r, g, b, 255))
            elif inside(x, y, 8.6, 4.6): im.putpixel((x, y), (122, 62, 6, 255))
    for x, y in ((6, 5), (6, 6), (5, 6)): im.putpixel((x, y), (255, 255, 240, 255))
    return im
def sparks(im):
    for x, y in ((1, 2), (14, 3), (1, 13), (14, 13)): im.putpixel((x, y), (255, 244, 190, 255))
    return im
def build():
    A = 'src/assets/zadyma/'
    sparks(star()).save(A + 'textures/item/bigwin.png')
    # emotka gwiazdki do tekstu (poziom setu z /ulepsz): znak E100 w czcionce zadyma:ikony
    star().crop((0, 1, 16, 15)).save(A + 'textures/font/gwiazda.png')
    json.dump({'providers': [{'type': 'bitmap', 'file': 'zadyma:font/gwiazda.png', 'height': 7, 'ascent': 7, 'chars': ['\uE100']}]}, open(A + 'font/ikony.json', 'w'))
    json.dump({'parent': 'minecraft:item/generated', 'textures': {'layer0': 'zadyma:item/bigwin'}}, open(A + 'models/item/bigwin.json', 'w'))
    json.dump({'model': {'type': 'minecraft:model', 'model': 'zadyma:item/bigwin'}}, open(A + 'items/bigwin.json', 'w'))
