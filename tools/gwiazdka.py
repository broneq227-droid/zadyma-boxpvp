# Emotka gwiazdki do tekstu (poziom setu z /ulepsz): znak E100 w czcionce zadyma:ikony. Uruchamia ja build.py.
import json
from PIL import Image
ART = """
.......o.......
......oho......
......oho......
.....ohhlo.....
.....ohllo.....
ooooohhlllooooo
owwhhhlllllllmo
.owhhllllllmmo.
..ohlllllllmo..
...ollllllmo...
..olllllllmmo..
..ollllmmmmdo..
..olmmooommdo..
..ooo.....ooo..""".strip().split('\n')
TOP = {'o': (178, 88, 0), 'w': (255, 255, 235), 'h': (255, 246, 160), 'l': (255, 219, 60), 'm': (255, 178, 26), 'd': (240, 146, 8)}
def star():
    im = Image.new('RGBA', (15, 14), (0, 0, 0, 0))
    for y, row in enumerate(ART):
        for x, ch in enumerate(row):
            if ch != '.': im.putpixel((x, y), tuple(min(255, round(c * (1.04 - y * .012))) if ch != 'w' else c for c in TOP[ch]) + (255,))
    return im
def build():
    A = 'src/assets/zadyma/'; star().save(A + 'textures/font/gwiazda.png')
    json.dump({'providers': [{'type': 'bitmap', 'file': 'zadyma:font/gwiazda.png', 'height': 7, 'ascent': 7, 'chars': ['\uE100']}]}, open(A + 'font/ikony.json', 'w'))
