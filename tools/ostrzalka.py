# Ostrzalka 16x16: skosna oselka z iskrami. Uruchamia ja build.py.
import json, os
from PIL import Image
ART = '''
...........w....
..........wyw...
...........w.ooo
..........oooABo
.w......ooABBCDo
wyw...ooABBCCDo.
.w..ooABBCCDDpo.
..ooABBCCDDppo..
.oABBCCDDppoo...
oABCCDDppoo.....
oBCDDppoo..w....
oDDppoo...wyw...
opPoo......w....
ooo.............
................
................
'''.strip('\n').split('\n')
C = {'o': '262B38', 'A': 'E4ECF5', 'B': 'B3C1D3', 'C': '8A9AB2', 'D': '66758F', 'p': 'C8743A', 'P': '9A5226', 'w': 'FFD95A', 'y': 'FFFBE0'}
def build():
    assert len(ART) == 16 and all(len(r) == 16 for r in ART), [len(r) for r in ART]
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    for y, r in enumerate(ART):
        for x, c in enumerate(r):
            if c != '.': im.putpixel((x, y), tuple(int(C[c][k:k + 2], 16) for k in (0, 2, 4)) + (255,))
    A = 'src/assets/zadyma/'
    for d in (A + 'textures/item', A + 'models/item', 'src/assets/minecraft/items'): os.makedirs(d, exist_ok=True)
    im.save(A + 'textures/item/ostrzalka.png')
    json.dump({'parent': 'minecraft:item/generated', 'textures': {'layer0': 'zadyma:item/ostrzalka'}}, open(A + 'models/item/ostrzalka.json', 'w'))
    model = lambda m: {'type': 'minecraft:model', 'model': m}
    json.dump({'model': {'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'cases': [{'when': 'ostrzalka', 'model': model('zadyma:item/ostrzalka')}],
                         'fallback': model('minecraft:item/flint')}}, open('src/assets/minecraft/items/flint.json', 'w'), indent=1)
    return im
