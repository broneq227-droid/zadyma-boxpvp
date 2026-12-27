# Runy (6 rodzajow x 3 jasnosci symbolu) i gwiezdny odlamek 16x16, nakladane na odlamek ametystu. Uruchamia je build.py.
import json, os
from PIL import Image
GLYPHS = {
    'sila': ('FF4545', ['..##..', '..##..', '..##..', '..##..', '######', '..##..', '..##..']),
    'odpornosc': ('46A0FF', ['######', '######', '##..##', '##..##', '##..##', '.####.', '..##..']),
    'szczescie': ('4FE36A', ['##..##', '##..##', '..##..', '##..##', '##..##', '..#...', '...#..']),
    'uderzenie': ('FFC52E', ['...###', '..##..', '.##...', '#####.', '..##..', '.##...', '##....']),
    'wampiryzm': ('B14DFF', ['..##..', '..##..', '.####.', '######', '######', '######', '.####.']),
    'drop': ('2FE0B5', ['..##..', '.####.', '######', '..##..', '..##..', '......', '######'])}
rgb = lambda c: tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
mix = lambda a, b, k: tuple(round(x + (y - x) * k) for x, y in zip(a, b))
def rune(name, tier):
    color, glyph = rgb(GLYPHS[name][0]), GLYPHS[name][1]
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0)); put = lambda p, c: im.putpixel(p, c + (255,))
    far = lambda x, y: ((x - 7.5) ** 2 + (y - 7.5) ** 2) ** .5
    for y in range(16):
        for x in range(16):
            d = far(x, y); side = (x + y - 15) / 15  # -1 lewy gorny rog, 1 prawy dolny
            if d > 7.95: continue
            if d > 6.95: put((x, y), rgb('20222C'))                                                     # obrys
            elif d > 5.75: put((x, y), mix(rgb('FFFFFF'), rgb('6E7688'), min(1, max(0, .5 + side * .95))))   # srebrna oprawa
            else: put((x, y), mix(rgb('343849'), rgb('14151D'), min(1, d / 5.8)))                         # ciemny kamien
    power = (.45, .75, 1)[tier - 1]; on = {(5 + x, 4 + y) for y, r in enumerate(glyph) for x, c in enumerate(r) if c == '#'}
    for x, y in on:  # poswiata wokol symbolu
        for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (x + a, y + b)
            if q not in on and far(*q) <= 5.75: put(q, mix(rgb('20222E'), color, .38 * power))
    for x, y in on: put((x, y), mix(rgb('2A2D3A'), mix(color, (255, 255, 255), max(0, .55 - (y - 4) * .13)), power))
    return im
# Czteroramienna gwiazda, biel z lekka szaroscia
SHARD = '''
.......oo.......
......oWLo......
..s...oWLo......
......oWLo...s..
.....oWWLLo.....
....oWWWLLLo....
.oooWWWWLLLLooo.
oWWWWWWWLLLLLLMo
oLLLLLMMDDDDDDDo
.oooLLMMDDDDooo.
....oLMMDDDo....
.....oMMDDo.....
......oMDo..s...
...s..oMDo......
......oMDo......
.......oo.......
'''.strip('\n').split('\n')
SHARD_C = {'o': '4A5063', 'W': 'FFFFFF', 'L': 'EEF1F6', 'M': 'D5DAE4', 'D': 'B9C0CE', 's': 'FFFFFF'}
# mala gwiazda 11x11 na srodku; przedmiot jest dzieki temu mniejszy niz runy
STAR = """
................
................
.......oo.......
......oWgo......
......oWgo......
.....oWWggo.....
...ooWWWgggoo...
..oWWWWWggggdo..
..oggggddddddo..
...oogggdddoo...
.....oggddo.....
......ogdo......
......ogdo......
.......oo.......
................
................""".strip().split('\n')
def shard():
    colors = {'o': '4A5063', 'W': 'FFFFFF', 'g': 'E4E8F0', 'd': 'B9C0D0'}
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    for y, row in enumerate(STAR):
        assert len(row) == 16, row
        for x, c in enumerate(row):
            if c != '.': im.putpixel((x, y), rgb(colors[c]) + (255,))
    return im
def build():
    A = 'src/assets/zadyma/'; model = lambda m: {'type': 'minecraft:model', 'model': m}; cases = []
    for n, im in [('odlamek', shard())] + [(f'runa_{g}_{t}', rune(g, t)) for g in GLYPHS for t in (1, 2, 3)]:
        im.save(f'{A}textures/item/{n}.png')
        json.dump({'parent': 'minecraft:item/generated', 'textures': {'layer0': f'zadyma:item/{n}'}}, open(f'{A}models/item/{n}.json', 'w'))
        cases.append({'when': n, 'model': model(f'zadyma:item/{n}')})
    json.dump({'model': {'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'cases': cases, 'fallback': model('minecraft:item/amethyst_shard')}},
              open('src/assets/minecraft/items/amethyst_shard.json', 'w'), indent=1)
