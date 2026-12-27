# Klucze do skrzyn 16x16: glowka w lewym gornym rogu, koncowka w prawym dolnym. Uruchamia je build.py.
import colorsys, json, os
from PIL import Image
T = 'src/assets/zadyma/textures/item'; M = 'src/assets/zadyma/models/item'
# 1 najjasniejszy ... 4 najciemniejszy kolor wypelnienia, o = obrys
KEY = '''
................
....oooo........
...o1122o.......
..o1oooo3o......
..o1o..o3o......
..o2o..o3o......
..o2oooo3o......
...o23332o......
....oooo31o.....
........o31o....
.........o31o...
.........o331o..
........o42o31o.
.........ooo332o
..........o42oo.
...........oo...
'''.strip('\n').split('\n')
COLORS = {'rzadka': (0.36, 0.95), 'epicka': (0.765, 0.85), 'kostiumow': (0.145, 1.0), 'czasu': (0.535, 0.65), 'petow': (0.07, 0.8)}  # odcien, nasycenie
SHADE = {'1': (0.35, 1.0), '2': (0.8, 1.0), '3': (1.0, 0.82), '4': (1.0, 0.62), 'o': (1.0, 0.27)}  # mnoznik nasycenia, jasnosc

def paint(hue, sat):
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    for y, row in enumerate(KEY):
        for x, c in enumerate(row):
            if c == '.': continue
            s, v = SHADE[c]; h = hue(x, y) if callable(hue) else hue
            im.putpixel((x, y), tuple(round(k * 255) for k in colorsys.hsv_to_rgb(h % 1, sat * s, v)) + (255,))
    return im

def build():
    for d in (T, M, 'src/assets/minecraft/items'): os.makedirs(d, exist_ok=True)
    for name, (h, s) in COLORS.items(): paint(h, s).save(f'{T}/klucz_{name}.png')
    frames = 16; strip = Image.new('RGBA', (16, 16 * frames))
    for f in range(frames): strip.paste(paint(lambda x, y: (x + y) / 26 - f / frames, 0.9), (0, 16 * f))
    strip.save(f'{T}/klucz_luckydrop.png'); json.dump({'animation': {'frametime': 2}}, open(f'{T}/klucz_luckydrop.png.mcmeta', 'w'))
    names = [*COLORS, 'luckydrop']
    for n in names: json.dump({'parent': 'minecraft:item/generated', 'textures': {'layer0': f'zadyma:item/klucz_{n}'}}, open(f'{M}/klucz_{n}.json', 'w'))
    model = lambda m: {'type': 'minecraft:model', 'model': m}
    # wybor po custom_model_data: kto nie ma paczki, widzi zwykly haczyk albo blok
    select = lambda cases, other: {'model': {'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'cases': cases, 'fallback': model(other)}}
    json.dump(select([{'when': f'klucz_{n}', 'model': model(f'zadyma:item/klucz_{n}')} for n in names], 'minecraft:item/tripwire_hook'), open('src/assets/minecraft/items/tripwire_hook.json', 'w'), indent=1)
    json.dump(select([{'when': 'luckydrop', 'model': model('zadyma:item/luckydrop')}], 'minecraft:block/crying_obsidian'), open('src/assets/minecraft/items/crying_obsidian.json', 'w'), indent=1)
