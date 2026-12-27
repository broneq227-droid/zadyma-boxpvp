# Moneta klanu 16x16 z tarcza, nakladana na zlota brylke. Uruchamia je build.py.
import json
from PIL import Image
PAL = {'o': '5A3208', 'h': 'FFF3B0', 'g': 'FFD23F', 'd': 'E8981C', 'e': 'B8690F', 's': '7A430B', 'r': 'E5383B', 'R': 'FF7A6E'}
ART = """
................
.....oooooo.....
...oohhhhggoo...
..ohhggggggddo..
..ohggssssggdo..
.ohggsRRrrsggdo.
.ohggsRrrrsggdo.
.ohggsrrrrsggdo.
.ohggsrrrrsggeo.
.oggggsrrsgggeo.
.oggggsrrsggdeo.
..oggggssggdeo..
..odgggggggdeo..
...ooddddeeoo...
.....oooooo.....
................""".strip().split('\n')
def build():
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    for y, row in enumerate(ART):
        assert len(row) == 16, row
        for x, c in enumerate(row):
            if c != '.': im.putpixel((x, y), tuple(int(PAL[c][i:i + 2], 16) for i in (0, 2, 4)) + (255,))
    A = 'src/assets/zadyma/'; im.save(f'{A}textures/item/moneta_klanu.png')
    json.dump({'parent': 'minecraft:item/generated', 'textures': {'layer0': 'zadyma:item/moneta_klanu'}}, open(f'{A}models/item/moneta_klanu.json', 'w'))
    model = lambda m: {'type': 'minecraft:model', 'model': m}
    json.dump({'model': {'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'cases': [{'when': 'moneta_klanu', 'model': model('zadyma:item/moneta_klanu')}],
                         'fallback': model('minecraft:item/gold_nugget')}}, open('src/assets/minecraft/items/gold_nugget.json', 'w'), indent=1)
