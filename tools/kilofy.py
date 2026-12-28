# Ozdoby kilofow: ostrze w kolorze setu i kamienie na trzonku, nakladane na zwykly diamentowy kilof z gry; konce ostrza zostaja diamentowe.
# Kolory jak w mieczach. Uruchamia je build.py.
import json
from PIL import Image
from miecze import COLORS, shade
# piksel: rozjasnienie (+) albo przyciemnienie (-)
HEAD = {(7, 3): .45, (8, 3): .25, (9, 3): .1, (10, 3): .1, (10, 4): 0, (11, 4): .1, (11, 5): .3, (12, 5): .1, (12, 6): 0, (13, 6): -.1, (13, 7): -.15, (13, 8): -.2, (13, 9): -.25}
GEMS = {(12, 3): .3, (10, 6): .2, (7, 9): 0, (3, 13): -.1}
def build():
    A = 'src/assets/zadyma/'; model = lambda m: {'type': 'minecraft:model', 'model': m}; cases = []
    for n, c in COLORS.items():
        im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
        for p, k in {**HEAD, **GEMS}.items(): im.putpixel(p, shade(c, k))
        im.save(f'{A}textures/item/kilof_{n}.png')
        json.dump({'parent': 'minecraft:item/handheld', 'textures': {'layer0': 'minecraft:item/diamond_pickaxe', 'layer1': f'zadyma:item/kilof_{n}'}}, open(f'{A}models/item/kilof_{n}.json', 'w'))
        cases.append({'when': f'kilof_{n}', 'model': model(f'zadyma:item/kilof_{n}')})
    json.dump({'model': {'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'cases': cases, 'fallback': model('minecraft:item/diamond_pickaxe')}}, open('src/assets/minecraft/items/diamond_pickaxe.json', 'w'), indent=1)
