# Buduje zadyma.zip: python3 tools/build.py (z glownego folderu). Potem w config.yml pluginu: adres z hashem commita i SHA-1.
import json, os, zipfile, hashlib
from PIL import Image
FONT = 'src/assets/zadyma/font'; os.makedirs(FONT, exist_ok=True); os.makedirs('src/assets/zadyma/textures/font', exist_ok=True)
logo = Image.open('tools/logo.png').convert('RGBA').resize((512, 86), Image.LANCZOS)
c = Image.new('RGBA', (512, 88), (0, 0, 0, 0)); c.paste(logo, (0, 1)); c.save('src/assets/zadyma/textures/font/logo.png', optimize=True)
icon = Image.new('RGBA', (128, 128), (0, 0, 0, 0)); icon.paste(c.resize((124, 21), Image.LANCZOS), (2, 53)); icon.save('src/pack.png')
bitmap = lambda name, height, ascent, chars: {'type': 'bitmap', 'file': f'zadyma:font/{name}.png', 'height': height, 'ascent': ascent, 'chars': [chars]}
# znak czcionki moze miec najwyzej 256 pikseli, wiec logo to dwie polowki
json.dump({'providers': [{'type': 'space', 'advances': {'\uE002': -1}}, bitmap('logo', 22, 20, '\uE000\uE001'), bitmap('logo', 33, 7, '\uE003\uE004')]}, open(FONT + '/logo.json', 'w'), indent=2)
import keys; keys.build()  # klucze do skrzyn
import ostrzalka; ostrzalka.build()
import miecze; miecze.build()
import kilofy; kilofy.build()
import dodatki; dodatki.build()
import zadymy; zadymy.build()  # po mieczach i kilofach
import runy; runy.build()
import eventowki; eventowki.build()
import bossbar; bossbar.build()
import kostiumy; kostiumy.build()
import bigwin; bigwin.build()
import gwiazdka; gwiazdka.build()
import serca; serca.build()  # po gwiazdce: ta sama czcionka
import czek; czek.build()
import moneta; moneta.build()
import coinflip; coinflip.build()
import strzalki; strzalki.build()
import rzadkie; rzadkie.build()  # na koncu: owija przedmioty z reszty paczki
json.dump({'pack': {'description': 'ZADYMA.GG', 'pack_format': 75, 'supported_formats': [15, 999], 'min_format': 15, 'max_format': 999}}, open('src/pack.mcmeta', 'w'), indent=2)
with zipfile.ZipFile('zadyma.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for d, _, fs in sorted(os.walk('src')):
        for f in sorted(fs):
            p = os.path.join(d, f); i = zipfile.ZipInfo(os.path.relpath(p, 'src'), (2026, 1, 1, 0, 0, 0)); i.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(i, open(p, 'rb').read())
print(hashlib.sha1(open('zadyma.zip', 'rb').read()).hexdigest(), os.path.getsize('zadyma.zip'))
