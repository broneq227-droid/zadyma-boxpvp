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

def nocny_lowca():
    navy, deep, teal, silver, glow = '1D2B4A', '131C33', '2C7F8C', 'C9D4E6', '7FF0E4'
    moon = {(3, 2), (4, 2), (2, 3), (3, 3), (2, 4), (2, 5), (3, 5), (3, 6), (4, 6), (5, 6), (4, 5)}
    def body(s, x, y, w):
        if s == 'przod' and (x, y) in moon: return silver if (x, y) != (2, 4) else glow
        if y == 9: return teal if x % 3 else silver
        if s == 'przod' and x + y in (1, 8 + 7): return teal
        if s == 'tyl': return teal if x in (0, 7) else deep if (x + y) % 5 == 0 else navy
        return deep if y > 9 or (x * 2 + y) % 6 == 0 else navy
    arm = lambda s, x, y, w: silver if y in (3, 8) else teal if y > 8 else deep if (x + y) % 4 == 0 else navy
    leg = lambda s, x, y, w: teal if s in ('bok', 'bok2') and x in (1, 2) else deep if (x + y) % 4 == 0 else navy
    return body, arm, leg, lambda s, x, y, w: silver if y == 7 else deep if y > 7 else None

def najemnik():
    coal, dark, lime, sand, strap = '3B4048', '262A31', 'A8E04A', 'B9A27A', '6E5B3C'
    def body(s, x, y, w):
        if y == 9: return dark if x not in (3, 4) else lime
        if s in ('przod', 'tyl'):
            if y == x + 1 or y == x + 2: return strap
            if s == 'przod' and 5 <= x <= 6 and 2 <= y <= 3: return lime
            if s == 'przod' and y in (6, 7) and x in (1, 2, 5, 6): return dark if y == 6 else strap
            return sand if 1 <= x <= 6 and y < 9 else coal
        return coal if y % 3 else dark
    arm = lambda s, x, y, w: dark if y > 9 else lime if y == 3 else sand if y < 3 else dark if y in (6, 7) else coal
    leg = lambda s, x, y, w: sand if s == 'przod' and y in (5, 6) else strap if y == 2 else dark if (x + y * 2) % 7 == 0 else coal
    return body, arm, leg, lambda s, x, y, w: dark if y > 9 else strap if y == 8 else coal if y > 7 else None

# --- glowy jako modele 3D (gra zaklada je na glowe gracza): kwadratowa glowa 8x8 na kazdej scianie i dodatki ---

def head_lowca(face, x, y):
    navy, deep, teal, glow, dark = '1D2B4A', '131C33', '2C7F8C', '7FF0E4', '0A0E1A'
    if face == 'przod':
        if 1 <= x <= 6 and 2 <= y <= 6:
            if y == 4 and x in (2, 5): return glow
            return dark if y < 6 else teal
        return teal if (x in (1, 6) and y == 1) or y == 7 else navy
    if face == 'gora': return teal if x in (3, 4) else navy
    return teal if y == 7 else deep if (x + y) % 5 == 0 else navy

def head_najemnik(face, x, y):
    coal, dark, lime, pale, sand = '3B4048', '262A31', 'A8E04A', 'E4FFB0', 'B9A27A'
    if face == 'przod':
        if y in (3, 4): return dark if x in (0, 7) else pale if y == 3 and x in (2, 3) else lime
        if y in (6, 7) and 2 <= x <= 5: return dark if (x + y) % 2 else sand
        return sand if y == 1 else coal
    if face == 'gora': return sand if x in (0, 7) else coal
    return sand if y == 1 else dark if y in (3, 4) else coal

def cube(a, b, uv):
    """uv: pole 16x16 albo jeden prostokat dla wszystkich scian"""
    return {'from': a, 'to': b, 'faces': {f: {'uv': uv[f] if isinstance(uv, dict) else uv, 'texture': '#0'} for f in ('north', 'south', 'east', 'west', 'up', 'down')}}

LO, HI = .6, 15.4  # troche wieksza od glowy gracza razem z druga warstwa skina
BOX = {'north': [0, 0, 4, 4], 'south': [4, 0, 8, 4], 'east': [8, 0, 12, 4], 'west': [12, 0, 16, 4], 'up': [0, 4, 4, 8], 'down': [4, 4, 8, 8]}
SWATCH = lambda n: [8 + n, 4, 9 + n, 5]  # jednolite pola na dodatki
HEADS = {
    # kaptur ze szpicem z tylu i rabkiem nad twarza
    'nocny_lowca': (head_lowca, ['1D2B4A', '2C7F8C', 'C9D4E6'], lambda: [
        cube([-.4, 14, -.8], [16.4, 16.4, 5], SWATCH(0)), cube([-.4, 3, -.8], [1.6, 14, 2], SWATCH(1)), cube([14.4, 3, -.8], [16.4, 14, 2], SWATCH(1)),
        cube([3, 11, 15.4], [13, 16.2, 18], SWATCH(0)), cube([5, 8, 15.4], [11, 11, 17], SWATCH(1)), cube([7, 14.8, -1.6], [9, 16.8, -.8], SWATCH(2))]),
    # helm z nausznikami, antena i filtrem
    'najemnik': (head_najemnik, ['262A31', 'A8E04A', 'B9A27A'], lambda: [
        cube([15.4, 5, 5], [17.4, 11, 11], SWATCH(0)), cube([-1.4, 5, 5], [.6, 11, 11], SWATCH(0)), cube([16, 11, 7], [17, 20, 8], SWATCH(0)), cube([15.8, 20, 6.8], [17.2, 21.4, 8.2], SWATCH(1)),
        cube([5, 1, -1.4], [11, 5, .6], SWATCH(0)), cube([2, 15.4, 2], [14, 16.6, 14], SWATCH(2))])}

def heads():
    for name, (paint_head, extra, parts) in HEADS.items():
        im = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
        for face, (ox, oy) in {'przod': (0, 0), 'tyl': (8, 0), 'bok': (16, 0), 'bok2': (24, 0), 'gora': (0, 8), 'dol': (8, 8)}.items():
            for y in range(8):
                for x in range(8):
                    n = random.Random(f'{name}{face}{x}{y}').uniform(.94, 1.06)
                    im.putpixel((ox + x, oy + y), shade(rgb(paint_head(face, x, y)), n * (1.06 - .02 * y)))
        for i, c in enumerate(extra):
            for y in (8, 9):
                for x in (0, 1): im.putpixel((16 + 2 * i + x, y), shade(rgb(c), 1 - .05 * ((x + y) % 2)))
        im.save(f'{ASSETS}/textures/item/glowa_{name}.png', optimize=True)
        json.dump({'textures': {'0': f'zadyma:item/glowa_{name}', 'particle': f'zadyma:item/glowa_{name}'}, 'gui_light': 'side', 'elements': [cube([LO] * 3, [HI] * 3, BOX)] + parts(),
                   'display': {'gui': {'rotation': [30, 205, 0], 'scale': [.58] * 3}, 'ground': {'translation': [0, 3, 0], 'scale': [.25] * 3}, 'fixed': {'scale': [.5] * 3}}}, open(f'{ASSETS}/models/item/glowa_{name}.json', 'w'))
        json.dump({'model': {'type': 'minecraft:model', 'model': f'zadyma:item/glowa_{name}'}}, open(f'{ASSETS}/items/glowa_{name}.json', 'w'))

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

SUITS = {'spiderman': spiderman, 'hulk': hulk, 'astronauta': astronauta, 'nocny_lowca': nocny_lowca, 'najemnik': najemnik}

def build():
    for d in ('equipment', 'items', 'models/item', 'textures/item'): os.makedirs(f'{ASSETS}/{d}', exist_ok=True)
    heads()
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
