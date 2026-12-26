# Ozdoby mieczy: kolorowa smuga na ostrzu i kamienie w jelcu, nakladane na zwykly diamentowy miecz z gry. Uruchamia je build.py.
import json, os
from PIL import Image
COLORS = {'quartz': 'EFE3D6', 'iron': 'D5DDDD', 'netherite': '4A4548', 'redstone': 'F0301A', 'copper': 'D0764F', 'gold': 'FFD93B',
          'emerald': '18E065', 'lapis': '2F6BE0', 'amethyst': 'B468F0', 'resin': 'FF8A1F'}
BLADE = [(13, 2), (12, 3), (11, 4), (10, 5), (9, 6), (8, 7), (7, 8)]
GEMS = [(3, 7), (4, 8), (9, 12), (7, 11), (1, 14)]
def shade(c, k):
    v = [int(c[i:i + 2], 16) for i in (0, 2, 4)]
    return tuple(round(x + (255 - x) * k) if k > 0 else round(x * (1 + k)) for x in v) + (255,)
def draw(c):
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    for i, p in enumerate(BLADE): im.putpixel(p, shade(c, .35 if i % 3 == 0 else 0 if i % 3 == 1 else -.18))
    for x, y in ((12, 2), (10, 4), (8, 6)): im.putpixel((x, y), shade(c, .5))  # jasne naciecia na krawedzi
    for i, p in enumerate(GEMS): im.putpixel(p, shade(c, .25 if i in (0, 2) else -.1))
    return im
def build():
    A = 'src/assets/zadyma/'
    for d in (A + 'textures/item', A + 'models/item', 'src/assets/minecraft/items'): os.makedirs(d, exist_ok=True)
    model = lambda m: {'type': 'minecraft:model', 'model': m}; cases = []
    for n, c in COLORS.items():
        draw(c).save(f'{A}textures/item/miecz_{n}.png')
        json.dump({'parent': 'minecraft:item/handheld', 'textures': {'layer0': 'minecraft:item/diamond_sword', 'layer1': f'zadyma:item/miecz_{n}'}}, open(f'{A}models/item/miecz_{n}.json', 'w'))
        cases.append({'when': f'miecz_{n}', 'model': model(f'zadyma:item/miecz_{n}')})
    json.dump({'model': {'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'cases': cases, 'fallback': model('minecraft:item/diamond_sword')}},
              open('src/assets/minecraft/items/diamond_sword.json', 'w'), indent=1)
