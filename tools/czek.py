# Czek 32x32: zielony banknot dolarowy (dwa w stosiku) z $ w medalionie. Uruchamia go build.py.
import json, os
from PIL import Image
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
mix = lambda a, b, k: tuple(round(x + (y - x) * max(0, min(1, k))) for x, y in zip(a, b))
OUT, LIGHT, MID, DEEP, PALE, WHITE = map(rgb, ('083A19', '8DF2A0', '2FBF55', '178A3A', 'D9FFDF', 'FFFFFF'))
DOLLAR = ('...##...', '.######.', '##.##.##', '##.##...', '.#####..', '...####.', '...##.##', '##.##.##', '.######.', '...##...')
def note(im, ox, oy, front):
    W, H = 28, 17; put = lambda x, y, c: im.putpixel((ox + x, oy + y), c + (255,)); cx, cy = 13.5, 8
    for y in range(H):
        for x in range(W):
            edge = min(x, W - 1 - x, y, H - 1 - y)
            if x in (0, W - 1) and y in (0, H - 1): continue
            t = (x + y * 1.4) / 48
            if edge == 0: c = OUT
            elif edge == 1: c = mix(LIGHT, MID, t * 1.1)
            elif edge == 2: c = mix(DEEP, OUT, .15 + t * .2)
            else: c = mix(mix(LIGHT, MID, .55), DEEP, t * .9)
            if front:
                d = (((x - cx) / 7.2) ** 2 + ((y - cy) / 6.4) ** 2) ** .5
                if d <= 1 and edge > 1: c = mix(DEEP, OUT, .2) if d > .86 else mix(PALE, LIGHT, .1 + t * .8)
                if (x, y) in ((4, 4), (5, 4), (4, 5), (22, 4), (23, 4), (23, 5), (4, 11), (4, 12), (5, 12), (23, 11), (23, 12), (22, 12)): c = PALE  # rogi
            put(x, y, c)
    if front:
        for j, row in enumerate(DOLLAR):
            for i, ch in enumerate(row):
                if ch == '#': put(10 + i, 3 + j, mix(DEEP, OUT, .35 + j * .04))
def build():
    A = 'src/assets/zadyma/'; im = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    note(im, 3, 5, False); note(im, 1, 9, True)
    im.save(A + 'textures/item/czek.png', optimize=True)
    meta = A + 'textures/item/czek.png.mcmeta'
    if os.path.exists(meta): os.remove(meta)
    json.dump({'parent': 'minecraft:item/generated', 'textures': {'layer0': 'zadyma:item/czek'}}, open(A + 'models/item/czek.json', 'w'))
    json.dump({'model': {'type': 'minecraft:model', 'model': 'zadyma:item/czek'}}, open(A + 'items/czek.json', 'w'))
