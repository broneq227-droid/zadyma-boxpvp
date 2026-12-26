# Ostrzalka 16x16: ciemna oselka w srebrnej krawedzi ze swiecacym ostrzem i iskrami, w stylu run. Uruchamia ja build.py.
import json, os
from PIL import Image
rgb = lambda c: tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
mix = lambda a, b, k: tuple(round(x + (y - x) * max(0, min(1, k))) for x, y in zip(a, b))
GLOW = rgb('B45CFF')
def draw():
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0)); put = lambda p, c: im.putpixel(p, c + (255,))
    # a = wzdluz oselki (lewy dol -> prawa gora), b = w poprzek (lewa gora -> prawy dol), w calych pikselach
    ab = lambda x, y: (x - y, x + y - 15)
    body = {(x, y) for x in range(16) for y in range(16) if abs(ab(x, y)[0]) <= 11 and abs(ab(x, y)[1]) <= 5 and abs(ab(x, y)[0]) + abs(ab(x, y)[1]) <= 15}
    for x, y in body:
        a, b = ab(x, y)
        if any((x + i, y + j) not in body for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))): c = rgb('20222C')
        elif b <= -3: c = mix(rgb('E9EDF5'), rgb('FFFFFF'), (a + 11) / 22)         # srebrna krawedz od swiatla
        elif b >= 3: c = mix(rgb('5C6376'), rgb('8E97AB'), (a + 11) / 22)          # bok w cieniu
        elif b in (0, -1) and abs(a) <= 7: c = mix(GLOW, (255, 255, 255), .75 if abs(a) <= 2 else .35 if abs(a) <= 5 else 0)
        elif abs(a) <= 8: c = mix(rgb('2A2D3A'), GLOW, .35)
        else: c = rgb('2A2D3A')
        put((x, y), c)
    for p, c in (((2, 3), 'FFFFFF'), ((3, 2), 'D9B3FF'), ((13, 12), 'FFFFFF'), ((12, 14), 'D9B3FF'), ((4, 5), 'D9B3FF')):
        if p not in body: put(p, rgb(c))
    return im
def build():
    im = draw(); A = 'src/assets/zadyma/'
    for d in (A + 'textures/item', A + 'models/item', 'src/assets/minecraft/items'): os.makedirs(d, exist_ok=True)
    im.save(A + 'textures/item/ostrzalka.png')
    json.dump({'parent': 'minecraft:item/generated', 'textures': {'layer0': 'zadyma:item/ostrzalka'}}, open(A + 'models/item/ostrzalka.json', 'w'))
    model = lambda m: {'type': 'minecraft:model', 'model': m}
    json.dump({'model': {'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'cases': [{'when': 'ostrzalka', 'model': model('zadyma:item/ostrzalka')}],
                         'fallback': model('minecraft:item/flint')}}, open('src/assets/minecraft/items/flint.json', 'w'), indent=1)
