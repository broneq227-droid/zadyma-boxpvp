# Stroje kostiumow nakladane na zbroje (uklad 64x32 jak zwykla zbroja). Uruchamia je build.py.
import json, os, random
from PIL import Image, ImageDraw
ASSETS = 'src/assets/zadyma'
BODY, ARM, LEG = (16, 16, 8), (40, 16, 4), (0, 16, 4)
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (255,)

def shade(color, f): return tuple(max(0, min(255, round(c * f))) for c in color[:3]) + (255,)

def paint(img, part, color):
    """color(sciana, x, y, szerokosc) -> kolor HEX albo None; sciany: bok, przod, bok2, tyl, gora, dol"""
    u, v, w = part
    for name, x0, y0, fw, fh in (('bok', u, v + 4, 4, 12), ('przod', u + 4, v + 4, w, 12), ('bok2', u + 4 + w, v + 4, 4, 12), ('tyl', u + 8 + w, v + 4, w, 12), ('gora', u + 4, v, w, 4), ('dol', u + 4 + w, v, w, 4)):
        for y in range(fh):
            for x in range(fw):
                c = color(name, x, 0 if name == 'gora' else 11 if name == 'dol' else y, fw)
                if c:
                    n = random.Random(f'{part}{name}{x}{y}').uniform(.94, 1.06)
                    img.putpixel((x0 + x, y0 + y), shade(rgb(c), n * (1.05 - 0.018 * y)))

def spiderman():
    red, dark, blue, black = 'D6322B', '9E1B1B', '2449B8', '14141C'
    web = lambda x, y: dark if y % 3 == 2 or (x + y // 3 * 2) % 4 == 0 else red
    emblem = {(3, 3), (4, 3), (3, 4), (4, 4), (3, 5), (4, 5), (2, 2), (5, 2), (1, 3), (6, 3), (2, 5), (5, 5), (2, 6), (5, 6), (1, 4), (6, 4)}
    def body(s, x, y, w):
        if s in ('przod', 'tyl'):
            if (x, y) in emblem: return black
            return blue if x in (0, 7) and y > 4 else blue if x in (1, 6) and y in (7, 8, 9) else web(x, y)
        return web(x, y) if s == 'gora' or y < 2 or y > 9 else blue
    arm = lambda s, x, y, w: web(x, y) if y < 4 or y > 7 or s == 'bok' else blue
    return body, arm, lambda s, x, y, w: blue, lambda s, x, y, w: web(x, y) if y > 5 or (y == 5 and s == 'przod' and x in (1, 2)) else None

def hulk():
    g, d, l, p, q = '4C9A2E', '33701E', '68BC42', '6A3A9A', '4B2672'
    chest = ['ggggggggg', 'glllglllg', 'glllglllg', 'dgggdgggd', 'gdddddddg', 'ggllgllgg', 'dgddgddgd', 'ggllgllgg', 'dgddgddgd', 'gggllgggg', 'pppppppp', 'qpppqppq']
    pal = {'g': g, 'd': d, 'l': l, 'p': p, 'q': q}
    def body(s, x, y, w):
        if y > 9: return p if (x + y) % 4 else q
        if s == 'przod': return pal[(chest[y][:4] + chest[y][:4][::-1])[x]]
        if s == 'tyl': return d if x in (3, 4) and y > 1 else l if y in (2, 3) and x in (1, 6) else g
        return d if y % 4 == 3 else g
    arm = lambda s, x, y, w: d if y in (5, 11) else l if s in ('przod', 'bok') and 1 <= y <= 3 and x in (1, 2) else g
    def leg(s, x, y, w):
        if y < 7 or (y == 7 and x % 2): return q if (x * 3 + y * 2) % 7 == 0 else p
        return d if y == 8 else g
    return body, arm, leg, lambda s, x, y, w: (d if y == 9 or x % 2 and y == 11 else g) if y > 8 else None

def astronauta():
    white, grey, dark, orange, blue = 'F1F3F7', 'B9C1CF', '5B6579', 'F07A1E', '2F6FD6'
    panel = {(2, 4): 'E5383B', (3, 4): '3FBF5A', (5, 4): blue, (2, 5): grey, (3, 5): 'FFD93D', (4, 4): grey, (4, 5): grey, (5, 5): '7FE0FF'}
    def body(s, x, y, w):
        if s == 'przod':
            if (x, y) in panel: return panel[x, y]
            if 1 <= x <= 6 and 3 <= y <= 6: return dark
            return orange if y == 9 else grey if y in (0, 11) or x in (0, 7) and y > 6 else white
        if s == 'tyl':
            if 1 <= x <= 6 and 1 <= y <= 8: return dark if x in (1, 6) or y in (1, 8) or y == 4 else grey
            return orange if y == 9 else white
        return orange if y == 9 else grey if y == 5 else white
    def arm(s, x, y, w):
        if y > 9: return dark
        if y == 9 or y == 5: return grey
        if s == 'bok' and y in (2, 3) and x in (1, 2): return blue if x == 1 else 'E5383B'
        return orange if y == 7 else white
    leg = lambda s, x, y, w: grey if y in (4, 5) else orange if y == 2 else white
    return body, arm, leg, lambda s, x, y, w: dark if y > 9 else grey if y == 7 else 'D5DAE4' if y > 7 else None

# Ikona 16x16: napiersnik z kolorami stroju; x = tulow i rekawy, o = obrys
ICON = """
................
..oooo....oooo..
.oxxxxo..oxxxxo.
.oxxxxxooxxxxxo.
.oxxxxxxxxxxxxo.
.oxxxxxxxxxxxxo.
.ooxxxxxxxxxxoo.
...oxxxxxxxxo...
...oxxxxxxxxo...
...oxxxxxxxxo...
...oxxxxxxxxo...
...oxxxxxxxxo...
...oxxxxxxxxo...
...oxxxxxxxxo...
...oooooooooo...
................""".strip().split('\n')
def icon(top):
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    def cloth(x, y):  # przod tulowia i rekawow ze stroju
        row = max(0, min(11, y - 2))
        return top.getpixel((20 + x - 4, 20 + row)) if 4 <= x <= 11 else top.getpixel((44 + (x if x < 4 else 15 - x) % 4, 20 + row))
    for y in range(16):
        for x in range(16):
            if ICON[y][x] == 'x': im.putpixel((x, y), cloth(x, y))
            elif ICON[y][x] == 'o': im.putpixel((x, y), shade(cloth(max(2, min(13, x)), y), .42))
    return im

SUITS = {'spiderman': spiderman, 'hulk': hulk, 'astronauta': astronauta}

def build():
    for d in ('equipment', 'items', 'models/item', 'textures/item'): os.makedirs(f'{ASSETS}/{d}', exist_ok=True)
    for name, suit in SUITS.items():
        body, arm, leg, boot = suit()
        top, legs = Image.new('RGBA', (64, 32), (0, 0, 0, 0)), Image.new('RGBA', (64, 32), (0, 0, 0, 0))
        paint(top, BODY, body); paint(top, ARM, arm); paint(top, LEG, boot); paint(legs, LEG, leg)
        for layer, img in (('humanoid', top), ('humanoid_leggings', legs)):
            path = f'{ASSETS}/textures/entity/equipment/{layer}'; os.makedirs(path, exist_ok=True); img.save(f'{path}/kostium_{name}.png', optimize=True)
        layers = {k: [{'texture': f'zadyma:kostium_{name}'}] for k in ('humanoid', 'humanoid_leggings')}
        json.dump({'layers': layers}, open(f'{ASSETS}/equipment/kostium_{name}.json', 'w'), indent=2)
        # ten sam stroj, gdy gracz nosi elytre
        json.dump({'layers': {**layers, 'wings': [{'texture': 'minecraft:elytra', 'use_player_texture': True}]}}, open(f'{ASSETS}/equipment/kostium_{name}_elytra.json', 'w'), indent=2)
        icon(top).save(f'{ASSETS}/textures/item/kostium_{name}.png')
        json.dump({'parent': 'minecraft:item/generated', 'textures': {'layer0': f'zadyma:item/kostium_{name}'}}, open(f'{ASSETS}/models/item/kostium_{name}.json', 'w'))
        json.dump({'model': {'type': 'minecraft:model', 'model': f'zadyma:item/kostium_{name}'}}, open(f'{ASSETS}/items/kostium_{name}.json', 'w'))
