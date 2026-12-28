# Moneta do /coinflip: zloty orzel, srebrna reszka i obracajaca sie w locie (klatki). Nakladana na slonecznik. Uruchamia je build.py.
import json
from PIL import Image
GOLD = {'o': '5A3208', 'h': 'FFF3B0', 'g': 'FFD23F', 'd': 'E8981C', 's': '8A4F0C'}
SILVER = {'o': '2B3040', 'h': 'FFFFFF', 'g': 'C9D2E3', 'd': '8E99B3', 's': '465069'}
EAGLE = """
................
.....oooooo.....
...oohhhhggoo...
..ohhggssgggdo..
..ohgggsssggdo..
.ohsgggssgggsdo.
.ohsssgssgsssdo.
.ohgsssssssssdo.
.ohggssssssggdo.
.ohggggssggggdo.
.ogggggssggggdo.
..oggsssssssdo..
..odgggssgggdo..
...ooddddddoo...
.....oooooo.....
................"""
NUMBER = """
................
.....oooooo.....
...oohhhhggoo...
..ohhggssgggdo..
..ohggsssgggdo..
.ohggssssggggdo.
.ohggssssggggdo.
.ohggggssggggdo.
.ohggggssggggdo.
.ohggggssggggdo.
.oggggssssgggdo.
..oggssssssgdo..
..odggggggggdo..
...ooddddddoo...
.....oooooo.....
................"""
def coin(art, pal):
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    for y, row in enumerate(art.strip().split('\n')):
        assert len(row) == 16, row
        for x, c in enumerate(row):
            if c != '.': im.putpixel((x, y), tuple(int(pal[c][i:i + 2], 16) for i in (0, 2, 4)) + (255,))
    return im
def build():
    A = 'src/assets/zadyma/'; heads, tails = coin(EAGLE, GOLD), coin(NUMBER, SILVER)
    turn = [(heads, 16), (heads, 11), (heads, 6), (heads, 3), (tails, 6), (tails, 11), (tails, 16), (tails, 11), (tails, 6), (tails, 3), (heads, 6), (heads, 11)]
    strip = Image.new('RGBA', (16, 16 * len(turn)), (0, 0, 0, 0))
    for i, (side, w) in enumerate(turn): strip.paste(side.resize((w, 16), Image.NEAREST), ((16 - w) // 2, 16 * i))
    for name, im in (('moneta_orzel', heads), ('moneta_reszka', tails), ('moneta_rzut', strip)):
        im.save(f'{A}textures/item/{name}.png')
        json.dump({'parent': 'minecraft:item/generated', 'textures': {'layer0': f'zadyma:item/{name}'}}, open(f'{A}models/item/{name}.json', 'w'))
    json.dump({'animation': {'frametime': 1}}, open(f'{A}textures/item/moneta_rzut.png.mcmeta', 'w'))
    model = lambda m: {'type': 'minecraft:model', 'model': m}
    json.dump({'model': {'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'cases': [{'when': n, 'model': model(f'zadyma:item/{n}')} for n in ('moneta_orzel', 'moneta_reszka', 'moneta_rzut')],
                         'fallback': model('minecraft:item/sunflower')}}, open('src/assets/minecraft/items/sunflower.json', 'w'), indent=1)
