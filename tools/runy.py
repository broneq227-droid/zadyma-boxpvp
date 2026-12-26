# Runy (4 rodzaje x 3 poziomy) i odlamek 16x16, nakladane na odlamek ametystu. Uruchamia je build.py.
import json, os
from PIL import Image
GLYPHS = {
    'sila': ('FF4D4D', ['..##..', '..##..', '..##..', '..##..', '######', '..##..', '..##..']),
    'odpornosc': ('4DA6FF', ['######', '#....#', '#.##.#', '#.##.#', '#....#', '.#..#.', '..##..']),
    'szczescie': ('5CE65C', ['##..##', '##..##', '..##..', '##..##', '##..##', '..#...', '...#..']),
    'uderzenie': ('FFC83D', ['...###', '..##..', '.##...', '#####.', '..##..', '.##...', '##....'])}
SHARD = '''
................
..........oo....
.........oABo...
........oABCo...
...o...oABBCo...
..oAo.oABBCDo...
..oBCooABBCDo...
..oBCDoBBCCDo...
..oBCDoBBCDo....
...oCDoBCCDo....
...oCDoBCDo.oo..
....oDoCCDooBAo.
....oooCDooCBBo.
......oDDoDCCo..
.......oo.oooo..
................
'''.strip('\n').split('\n')
SHARD_C = {'o': '2A1040', 'A': 'FBE8FF', 'B': 'E07BFF', 'C': 'A63DF0', 'D': '6A1FB5'}
rgb = lambda c, k=0: tuple(round(v + (255 - v) * k) if k > 0 else round(v * (1 + k)) for v in (int(c[i:i + 2], 16) for i in (0, 2, 4))) + (255,)
def rune(name, tier):
    color, glyph = GLYPHS[name]; im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    cut = {0: 3, 1: 1, 2: 0, 13: 0, 14: 1, 15: 3}
    inside = lambda x, y: 0 <= y < 16 and 2 + cut.get(y, 0) <= x <= 13 - cut.get(y, 0)
    for y in range(16):
        for x in range(16):
            if not inside(x, y): continue
            edge = not all(inside(x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            light = .22 if x <= 4 or y <= 1 else -.2 if x >= 11 or y >= 14 else 0
            im.putpixel((x, y), rgb('1D1F29') if edge else rgb('5B6072', light + (.06 if (x * 7 + y * 5) % 9 == 0 else 0)))
    for y, r in enumerate(glyph):
        for x, c in enumerate(r):
            if c == '#': im.putpixel((5 + x, 3 + y), rgb(color, .45 if y < 2 else 0 if y < 5 else -.18))
    for i, x in enumerate((5, 7, 9)):  # poziom runy: swiecace kropki
        for dx in (0, 1): im.putpixel((x + dx, 12), rgb(color, .3) if i < tier else rgb('30333F'))
    return im
def shard():
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    for y, r in enumerate(SHARD):
        for x, c in enumerate(r):
            if c != '.': im.putpixel((x, y), rgb(SHARD_C[c]))
    return im
def build():
    assert len(SHARD) == 16 and all(len(r) == 16 for r in SHARD), [len(r) for r in SHARD]
    A = 'src/assets/zadyma/'; model = lambda m: {'type': 'minecraft:model', 'model': m}; cases = []
    for n, im in [('odlamek', shard())] + [(f'runa_{g}_{t}', rune(g, t)) for g in GLYPHS for t in (1, 2, 3)]:
        im.save(f'{A}textures/item/{n}.png')
        json.dump({'parent': 'minecraft:item/generated', 'textures': {'layer0': f'zadyma:item/{n}'}}, open(f'{A}models/item/{n}.json', 'w'))
        cases.append({'when': n, 'model': model(f'zadyma:item/{n}')})
    json.dump({'model': {'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'cases': cases, 'fallback': model('minecraft:item/amethyst_shard')}},
              open('src/assets/minecraft/items/amethyst_shard.json', 'w'), indent=1)
