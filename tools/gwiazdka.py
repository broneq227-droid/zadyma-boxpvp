# Emotka gwiazdki do tekstu (poziom setu z /ulepsz): znak E100 w czcionce zadyma:ikony. Uruchamia ja build.py.
import json, math
from PIL import Image
W, H, CX, CY, BIG, SMALL = 25, 24, 12, 12.7, 12.4, 6.6
mix = lambda a, b, k: tuple(round(x + (y - x) * max(0, min(1, k))) for x, y in zip(a, b))
POINTS = [(CX + math.sin(i * math.pi / 5) * (SMALL if i % 2 else BIG), CY - math.cos(i * math.pi / 5) * (SMALL if i % 2 else BIG)) for i in range(10)]
def inside(x, y):
    hit = False
    for (ax, ay), (bx, by) in zip(POINTS, POINTS[1:] + POINTS[:1]):
        if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax: hit = not hit
    return hit
def star():
    full = {(x, y) for x in range(W) for y in range(H) if sum(inside(x + (i - 1.5) / 4, y + (j - 1.5) / 4) for i in range(4) for j in range(4)) >= 7}
    full |= {(W - 1 - x, y) for x, y in full}
    ring = lambda s: {(x, y) for x, y in s if any((x + a, y + b) not in s for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))}
    outline = ring(full); core = full - outline; rim = ring(core)
    outline = {(x, y) for x, y in outline if any((x + a, y + b) in core for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))}; full = outline | core  # bez wystajacych rogow
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for x, y in full:
        light = (x - CX) * .55 + (y - CY)  # im mniej, tym blizej swiatla z lewej gory
        if (x, y) in outline: c = mix((168, 58, 0), (112, 32, 0), y / H)
        elif (x, y) in rim: c = mix((255, 226, 160), (255, 176, 70), (light + 13) / 11) if light < -2 else mix((255, 140, 24), (214, 84, 0), (light + 2) / 11)
        else: c = mix((255, 172, 58), (255, 122, 12), (light + 10) / 18)
        im.putpixel((x, y), c + (255,))
    for x, y in ((10, 8), (10, 9), (9, 9), (9, 10), (8, 10), (11, 7)):
        if (x, y) in core: im.putpixel((x, y), (255, 246, 224, 255))
    return im
def build():
    A = 'src/assets/zadyma/'; star().save(A + 'textures/font/gwiazda.png')
    json.dump({'providers': [{'type': 'bitmap', 'file': 'zadyma:font/gwiazda.png', 'height': 12, 'ascent': 9, 'chars': ['\uE100']}]}, open(A + 'font/ikony.json', 'w'))
