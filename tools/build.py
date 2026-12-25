# Buduje zadyma.zip: python3 tools/build.py (z glownego folderu). Potem w config.yml pluginu: adres z hashem commita i SHA-1.
import json, os, zipfile, hashlib, subprocess, sys
from PIL import Image
subprocess.run([sys.executable, 'tools/gui.py'], check=True)
FONT = 'src/assets/zadyma/font'; os.makedirs(FONT, exist_ok=True)
logo = Image.open('tools/logo.png').convert('RGBA').resize((512, 86), Image.LANCZOS)
c = Image.new('RGBA', (512, 88), (0, 0, 0, 0)); c.paste(logo, (0, 1)); c.save('src/assets/zadyma/textures/font/logo.png', optimize=True)
icon = Image.new('RGBA', (128, 128), (0, 0, 0, 0)); icon.paste(c.resize((124, 21), Image.LANCZOS), (2, 53)); icon.save('src/pack.png')
bitmap = lambda name, height, ascent, chars: {'type': 'bitmap', 'file': f'zadyma:font/{name}.png', 'height': height, 'ascent': ascent, 'chars': [chars]}
# znak czcionki moze miec najwyzej 256 pikseli, wiec logo to dwie polowki
json.dump({'providers': [{'type': 'space', 'advances': {'\uE002': -1}}, bitmap('logo', 22, 20, '\uE000\uE001')]}, open(FONT + '/logo.json', 'w'), indent=2)
json.dump({'providers': [{'type': 'space', 'advances': {'\uE020': -8, '\uE021': -153, '\uE022': -1, '\uE023': -145}},
    bitmap('menu5', 204, 13, '\uE010'), bitmap('menu6', 222, 13, '\uE011'), bitmap('skrzynia5', 204, 13, '\uE012'),
    bitmap('logo_menu', 30, 30, '\uE013\uE014')]}, open(FONT + '/gui.json', 'w'), indent=2)
json.dump({'pack': {'description': 'ZADYMA.GG', 'pack_format': 75, 'supported_formats': [15, 999], 'min_format': 15, 'max_format': 999}}, open('src/pack.mcmeta', 'w'), indent=2)
with zipfile.ZipFile('zadyma.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for d, _, fs in sorted(os.walk('src')):
        for f in sorted(fs):
            p = os.path.join(d, f); i = zipfile.ZipInfo(os.path.relpath(p, 'src'), (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(i, open(p, 'rb').read())
print(hashlib.sha1(open('zadyma.zip', 'rb').read()).hexdigest(), os.path.getsize('zadyma.zip'))
