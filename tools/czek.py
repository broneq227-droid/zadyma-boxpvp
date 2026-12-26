# Czek 16x16: zielony banknot z $ na srodku. Uruchamia go build.py.
import json, os
from PIL import Image
ART = '''
................
................
................
oooooooooooooooo
ogggggggggggggdo
oglllllSlllllldo
oglmmmSSSSmmmldo
oglmmSmSmmmmmldo
oglmmmSSSmmmmldo
oglmmmmSmSmmmldo
oglmmSSSSmmmmldo
oglllllSlllllldo
odddddddddddddDo
oooooooooooooooo
................
................'''.strip().split('\n')
COLORS = {'o': '0B4A20', 'g': '9CF5A8', 'l': '4FD96C', 'm': '27B34A', 'd': '1C8C38', 'D': '14702B', 'S': 'FFFFFF'}
def build():
    A = 'src/assets/zadyma/'; im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    for y, row in enumerate(ART):
        for x, ch in enumerate(row):
            if ch != '.': im.putpixel((x, y), tuple(int(COLORS[ch][i:i + 2], 16) for i in (0, 2, 4)) + (255,))
    im.save(A + 'textures/item/czek.png', optimize=True)
    meta = A + 'textures/item/czek.png.mcmeta'
    if os.path.exists(meta): os.remove(meta)
    json.dump({'parent': 'minecraft:item/generated', 'textures': {'layer0': 'zadyma:item/czek'}}, open(A + 'models/item/czek.json', 'w'))
    json.dump({'model': {'type': 'minecraft:model', 'model': 'zadyma:item/czek'}}, open(A + 'items/czek.json', 'w'))
