# Buduje zadyma.zip: python3 tools/build.py (z glownego folderu). Potem w config.yml pluginu: adres z hashem commita i SHA-1.
import json, os, zipfile, hashlib
from PIL import Image
import gui
litery, ikony = gui.rysuj()
FONT = 'src/assets/zadyma/font'; os.makedirs(FONT, exist_ok=True)
logo = Image.open('tools/logo.png').convert('RGBA').resize((512, 86), Image.LANCZOS)
c = Image.new('RGBA', (512, 88), (0, 0, 0, 0)); c.paste(logo, (0, 1)); c.save('src/assets/zadyma/textures/font/logo.png', optimize=True)
icon = Image.new('RGBA', (128, 128), (0, 0, 0, 0)); icon.paste(c.resize((124, 21), Image.LANCZOS), (2, 53)); icon.save('src/pack.png')
bitmap = lambda name, height, ascent, chars: {'type': 'bitmap', 'file': f'zadyma:font/{name}.png', 'height': height, 'ascent': ascent, 'chars': [chars]}
# znak czcionki moze miec najwyzej 256 pikseli, wiec logo to dwie polowki
json.dump({'providers': [{'type': 'space', 'advances': {'\uE002': -1}}, bitmap('logo', 22, 20, '\uE000\uE001')]}, open(FONT + '/logo.json', 'w'), indent=2)
przesun = {chr(0xE200 + k): 2 ** k for k in range(8)} | {chr(0xE210 + k): -2 ** k for k in range(8)}
pola = [bitmap(n, 18, -4 - 18 * r, chr(0xE100 + t * 6 + r)) for t, n in enumerate(('pole', 'pole_zielone', 'pole_czerwone')) for r in range(6)]
json.dump({'providers': [{'type': 'space', 'advances': przesun}, bitmap('okno5', 204, 13, '\uE010'), bitmap('okno6', 222, 13, '\uE011'), *pola,
    bitmap('tab_lewy', 24, 21, '\uE120'), bitmap('tab_prawy', 24, 21, '\uE121'), *(bitmap(f'tab_{2 ** k}', 24, 21, chr(0xE122 + k)) for k in range(8))]},
    open(FONT + '/gui.json', 'w'), indent=2)
arkusz = litery + ['\0'] * (-len(litery) % 16)
json.dump({'providers': [{'type': 'space', 'advances': {' ': 4}}, {'type': 'bitmap', 'file': 'zadyma:font/litery.png', 'height': 16, 'ascent': 15,
    'chars': [''.join(arkusz[i:i + 16]) for i in range(0, len(arkusz), 16)]}]}, open(FONT + '/tytul.json', 'w'), indent=2)
for d in ('items', 'models/item'): os.makedirs('src/assets/zadyma/' + d, exist_ok=True)
for n in ikony:
    json.dump({'model': {'type': 'minecraft:model', 'model': 'zadyma:item/' + n}}, open(f'src/assets/zadyma/items/{n}.json', 'w'))
    json.dump({'parent': 'minecraft:item/generated', 'textures': {'layer0': 'zadyma:item/' + n}}, open(f'src/assets/zadyma/models/item/{n}.json', 'w'))
os.makedirs('src/assets/minecraft/lang', exist_ok=True)
for jezyk in ('en_us', 'pl_pl'): json.dump({'container.inventory': ''}, open(f'src/assets/minecraft/lang/{jezyk}.json', 'w'))  # bez napisu "Ekwipunek"
json.dump({'pack': {'description': 'ZADYMA.GG', 'pack_format': 75, 'supported_formats': [15, 999], 'min_format': 15, 'max_format': 999}}, open('src/pack.mcmeta', 'w'), indent=2)
with zipfile.ZipFile('zadyma.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for d, _, fs in sorted(os.walk('src')):
        for f in sorted(fs):
            p = os.path.join(d, f); i = zipfile.ZipInfo(os.path.relpath(p, 'src'), (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(i, open(p, 'rb').read())
print(hashlib.sha1(open('zadyma.zip', 'rb').read()).hexdigest(), os.path.getsize('zadyma.zip'))
