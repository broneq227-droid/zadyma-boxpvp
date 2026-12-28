# Przedmioty z /eventowki 16x16, nakladane na rozne przedmioty gry. Uruchamia je build.py.
import json, os
from PIL import Image
ROD = {'o': '20222C', 'R': 'FF7A7A', 'r': 'D11F2B', 'k': '6E0F18', 'g': '9AA5BC', 'h': '6C7690', 'w': 'F4F7FC', 'd': 'A9B4C9'}
# nazwa: (przedmiot gry, rodzic modelu, kolory, rysunek)
ART = {'usuwacz_pajeczyn': ('blaze_rod', 'handheld', {'o': '20222C', 'w': 'FFFFFF', 'l': 'E4E9F2', 'g': 'B9C3D6', 'h': '8E99B3', 'b': '6CC8FF', 'c': 'C8ECFF', 'd': '2F7FD0', 'k': '5A3A22', 'm': '8A5A33', 's': 'FFFFFF'}, '''
.......w...w....
...s....g.g..w..
.....w..wlw.g...
......gwgbgw....
.......lbcbl.gw.
.....wgbccdbg...
.......lbdbl....
......gwgbgw....
.....wokg.w.g...
....omko.g...w..
...omko..w......
..omko......s...
.oomo...........
ohgo............
oggo............
.oo.............
'''),
       'kotwica': ('fishing_rod', 'handheld_rod', ROD, '''
................
.............oo.
............oRRo
...........oRrog
..........oRro.h
.........oRro.g.
........oRro..h.
.......oRro..g..
......oRro..gwg.
.....oRro..owwdo
....oRro..owwwdd
...ogko....owdo.
..ogko...wo.wd.o
.ogko....wwowdod
.oko......wwwdd.
.oo........wdd..
'''),
       'kotwica_rzut': ('fishing_rod', 'handheld_rod', ROD, '''
................
.............oo.
............oRRo
...........oRro.
..........oRro..
.........oRro...
........oRro....
.......oRro.....
......oRro......
.....oRro.......
....oRro........
...ogko.........
..ogko..........
.ogko...........
.oko............
.oo.............
'''),
       'bomba': ('fire_charge', 'generated', {'o': '2A0E10', 'R': 'FF7468', 'r': 'E0352F', 'k': '9E1B1F', 'c': 'F3E3C2', 'e': 'C9AE82', 'b': '23262F', 's': '4A5063', 'g': '7CFF6B', 'G': '1E5A2A', 't': 'C79A5B', 'f': 'FF7A1A', 'y': 'FFD93B', 'W': 'FFFFFF'}, '''
...........f.y..
..........yWyf..
.........tyyf...
.......tt...y...
..ooo.otooooo...
.oceooceeoceeo..
.oRrkoRrrkoRrko.
.oRrkoRrrkoRrko.
.obssssssssssbo.
.obsGGGGGGGGsbo.
.obsGgGggGgGsbo.
.obssssssssssbo.
.oRrkoRrrkoRrko.
.oRrkoRrrkoRrko.
.orkkorrkkorkko.
..ooo.oooo.ooo..
'''),
       'pole_zaglady': ('echo_shard', 'generated', {'o': '050308', 'b': '1A0F22', 'v': '3A1A4A', 'f': '6B1F78', 'W': 'F4EEE2', 'w': 'D5CBBB', 'g': 'A0937F', 'h': '6C5F52', 'r': 'FF2A2A', 'R': 'FFB08A', 'k': '8A0F18'}, '''
...f......f.....
..fv..f...vf..f.
..vb.fvf.fbv.fv.
.fbbvvbbvvbbfbv.
.vboooooooooobbf
fbooWWWWWWwwoobv
vboWWWWWWWwwgobv
vboWooWWooowgobb
.boWokrWokrwgob.
.boWkrRwkrRggob.
..ooWWkowwgghob.
..booWWwwgghoob.
...booohohohob..
...bowowowoob...
....booooobb....
......bbbb......
''')}
# wedka po zarzuceniu ma inny obrazek: nazwa -> nazwa po zarzuceniu
CAST = {'kotwica': 'kotwica_rzut'}
rgb = lambda c: tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) + (255,)
def draw(name):
    rows = ART[name][3].strip('\n').split('\n'); assert len(rows) == 16 and all(len(r) == 16 for r in rows), [len(r) for r in rows]
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c != '.': im.putpixel((x, y), rgb(ART[name][2][c]))
    return im
def build():
    A = 'src/assets/zadyma/'; model = lambda m: {'type': 'minecraft:model', 'model': m}; items = {}
    when_cast = lambda on, off: {'type': 'minecraft:condition', 'property': 'minecraft:fishing_rod/cast', 'on_true': model(on), 'on_false': model(off)}
    for n, (item, parent, _, _) in ART.items():
        draw(n).save(f'{A}textures/item/{n}.png')
        json.dump({'parent': 'minecraft:item/' + parent, 'textures': {'layer0': f'zadyma:item/{n}'}}, open(f'{A}models/item/{n}.json', 'w'))
        if n not in CAST.values():
            look = when_cast(f'zadyma:item/{CAST[n]}', f'zadyma:item/{n}') if n in CAST else model(f'zadyma:item/{n}')
            items.setdefault(item, []).append({'when': n, 'model': look})
    for item, cases in items.items():
        plain = when_cast('minecraft:item/fishing_rod_cast', 'minecraft:item/fishing_rod') if item == 'fishing_rod' else model('minecraft:item/' + item)
        json.dump({'model': {'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'cases': cases, 'fallback': plain}},
                  open(f'src/assets/minecraft/items/{item}.json', 'w'), indent=1)
