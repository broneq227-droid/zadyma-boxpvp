# Emotki serc na pasek po ciosie: znak E101 = czerwone, E102 = zlote (zlote jablko), czcionka zadyma:ikony. Uruchamia je build.py po gwiazdka.py.
import json
from PIL import Image
ART = ['..kk.kk..', '.krrkrrk.', 'krwrrrrrk', 'krwrrrrrk', 'krrrrrrdk', '.krrrrdk.', '..krrdk..', '...kdk...', '....k....']
LOOKS = {'serce': ('\uE101', {'k': '2A0306', 'r': 'FF2B33', 'w': 'FFD0D0', 'd': 'B8101E'}), 'serce_zlote': ('\uE102', {'k': '3A2200', 'r': 'FFCB1E', 'w': 'FFFAD6', 'd': 'DB8D00'})}
def build():
    A = 'src/assets/zadyma/'; font = json.load(open(A + 'font/ikony.json'))
    for name, (char, colors) in LOOKS.items():
        im = Image.new('RGBA', (9, 9), (0, 0, 0, 0))
        for y, row in enumerate(ART):
            for x, c in enumerate(row):
                if c != '.': im.putpixel((x, y), tuple(int(colors[c][i:i + 2], 16) for i in (0, 2, 4)) + (255,))
        im.save(A + f'textures/font/{name}.png')
        font['providers'].append({'type': 'bitmap', 'file': f'zadyma:font/{name}.png', 'height': 9, 'ascent': 8, 'chars': [char]})
    json.dump(font, open(A + 'font/ikony.json', 'w'))
