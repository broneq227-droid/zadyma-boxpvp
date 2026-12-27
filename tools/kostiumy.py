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

def pudzian():
    """Umiesniony silacz: gola klata, pas ciezarowca, spodenki i owijki na nadgarstkach."""
    skin, hi, lo, deep = 'D9A078', 'EDBB93', 'B57A55', '8F5A3C'
    belt, buckle, shorts, stripe, wrap = '4A2E1C', 'E6B84A', 'B3262B', 'F2F2F2', 'E9E4D8'
    pal = {'s': skin, 'h': hi, 'l': lo, 'd': deep}
    front = ['lsll', 'shhs', 'hhhl', 'shhd', 'lddd', 'slhl', 'ldld', 'slhl', 'ldld']  # lewa polowa: bark, klata, szesciopak
    back = ['shsl', 'hhsd', 'hhsd', 'shhd', 'lshd', 'dlsd', 'sdld', 'ssld', 'slsd']
    def body(s, x, y, w):
        if y in (9, 10): return buckle if s == 'przod' and x in (3, 4) else belt
        if y == 11: return shorts
        if s in ('przod', 'tyl'): return pal[(front if s == 'przod' else back)[y][min(x, 7 - x)]]
        return lo if y % 3 == 2 else skin
    def arm(s, x, y, w):
        if y in (9, 10): return wrap if (x + y) % 3 else 'CFC7B4'
        if y == 11: return skin
        if y in (0, 1): return hi if x in (1, 2) else skin          # bark
        if y == 2: return lo
        if y in (3, 4, 5): return hi if x in (1, 2) and y < 5 else lo if x == 3 else skin  # biceps
        return deep if y == 6 and x in (1, 2) else lo if x == 3 else skin
    def leg(s, x, y, w):
        if y < 6: return stripe if s in ('bok', 'bok2') and x in (1, 2) else shorts
        return lo if y == 6 or x == 3 else hi if s == 'przod' and x == 1 and y < 9 else skin
    return body, arm, leg, lambda s, x, y, w: '1E1F24' if y > 9 else stripe if y == 9 else None

def lowca():
    """Wysuszony na pustyni nieumarly lowca: popekana skora, bandaze i poszarpany plaszcz."""
    skin, crack, bone, band, cloth, rag, sash = '9C8257', '5F4A2C', 'D8CBA2', 'CDB98C', '5A3B2A', '3E281D', '2F8F83'
    dry = lambda x, y, k: crack if (x * 5 + y * 3 + k) % 11 == 0 else skin
    def body(s, x, y, w):
        if y == 8: return sash
        if s == 'przod':
            if x in (2, 3, 4, 5) and 1 <= y <= 6: return bone if y % 2 == 0 and x != 3 else crack if y % 2 == 0 else dry(x, y, 2)  # zebra
            return cloth if (x + y) % 5 else rag
        if s == 'tyl' and x + 1 == y: return bone  # pas od kolczanu
        return rag if y > 9 and (x + y) % 2 else cloth if (x * 3 + y) % 7 else rag
    def arm(s, x, y, w):
        if y < 4: return cloth if y < 3 or x % 2 else rag
        return band if y in (5, 6, 9) or (y == 8 and x > 1) else dry(x, y, 0)
    def leg(s, x, y, w):
        if y < 5 or (y == 5 and x % 2): return rag if (x + y * 2) % 5 == 0 else cloth
        return band if y in (7, 8) and (x + y) % 4 else dry(x, y, 4)
    return body, arm, leg, lambda s, x, y, w: (band if y == 9 else dry(x, y, 1)) if y > 8 else None

# --- glowy jako modele 3D (gra zaklada je na glowe gracza): kwadratowa glowa 8x8 na kazdej scianie i dodatki ---

def head_pudzian(face, x, y):
    skin, hi, lo, hair, sweat = 'D9A078', 'EDBB93', 'B57A55', '3A2A20', 'B3262B'
    if face == 'gora': return hair
    if y == 2: return sweat  # opaska
    if face == 'przod':
        if y < 2: return hair if y == 0 else skin
        if y == 3: return hair if x in (1, 2, 5, 6) else skin
        if y == 4: return {1: 'FFFFFF', 2: '2B4C7E', 5: '2B4C7E', 6: 'FFFFFF'}.get(x, skin)
        if y == 5: return lo if x in (3, 4) else hi if x in (1, 6) else skin
        if y == 6: return '7A3B32' if 2 <= x <= 5 else skin
        return lo if x in (0, 3, 4, 7) else skin
    return hair if y < 2 or face == 'tyl' and y < 4 else lo if y == 7 else skin

def head_lowca(face, x, y):
    skin, crack, bone, scarf, dark, eye, sash = '9C8257', '5F4A2C', 'D8CBA2', '5A3B2A', '1C130C', 'FFB23E', '2F8F83'
    dry = crack if (x * 5 + y * 3) % 9 == 0 else skin
    if face == 'gora': return scarf if (x + y) % 4 else '3E281D'
    if y < 2: return sash if y == 1 else scarf
    if face == 'przod':
        if y in (3, 4) and x in (1, 2, 5, 6): return eye if y == 4 and x in (2, 5) else dark
        if y == 5 and x in (3, 4): return dark
        if y == 6 and 1 <= x <= 6: return bone if x % 2 else dark
        return dry
    return scarf if face == 'tyl' and (y < 7 or x % 2) else 'CDB98C' if y == 5 else dry

def cube(a, b, uv):
    """uv: pole 16x16 albo jeden prostokat dla wszystkich scian"""
    return {'from': a, 'to': b, 'faces': {f: {'uv': uv[f] if isinstance(uv, dict) else uv, 'texture': '#0'} for f in ('north', 'south', 'east', 'west', 'up', 'down')}}

LO, HI = .6, 15.4  # troche wieksza od glowy gracza razem z druga warstwa skina
BOX = {'north': [0, 0, 4, 4], 'south': [4, 0, 8, 4], 'east': [8, 0, 12, 4], 'west': [12, 0, 16, 4], 'up': [0, 4, 4, 8], 'down': [4, 4, 8, 8]}
SWATCH = lambda n: [8 + n, 4, 9 + n, 5]  # jednolite pola na dodatki
HEADS = {
    # opaska z wezlem z tylu, uszy i mocna szczeka
    'pudzian': (head_pudzian, ['B3262B', 'D9A078', '3A2A20'], lambda: [
        cube([-.2, 9.8, -.2], [16.2, 12, 16.2], SWATCH(0)), cube([6.4, 9.6, 16], [9.6, 12.2, 17.6], SWATCH(0)), cube([5.4, 6, 16.2], [7.2, 10, 17], SWATCH(0)), cube([9, 5, 16.2], [10.8, 10, 17], SWATCH(0)),
        cube([15.4, 5.4, 7], [16.8, 9, 9.6], SWATCH(1)), cube([-.8, 5.4, 7], [.6, 9, 9.6], SWATCH(1)), cube([2.4, 0, -.4], [13.6, 2.6, 2], SWATCH(1)), cube([1.6, 15.4, 1.6], [14.4, 16.4, 14.4], SWATCH(2))]),
    # chusta zawinieta na glowie, zwisajacy koniec i szal pod broda
    'lowca': (head_lowca, ['5A3B2A', '2F8F83', '3E281D'], lambda: [
        cube([-.6, 13.4, -.8], [16.6, 16.6, 16.4], SWATCH(0)), cube([-.8, 12, -1], [16.8, 13.4, 16.6], SWATCH(1)), cube([3, 16.6, 3], [13, 18.2, 13], SWATCH(0)),
        cube([10, 3, 16], [14, 13, 17.2], SWATCH(2)), cube([-.6, -.6, -.8], [16.6, 1.6, 16.4], SWATCH(2))])}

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

SUITS = {'spiderman': spiderman, 'hulk': hulk, 'astronauta': astronauta, 'pudzian': pudzian, 'lowca': lowca}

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
