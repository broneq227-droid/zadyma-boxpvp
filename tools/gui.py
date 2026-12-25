# Rysuje okna menu z klockow: podstawa, pola na przedmioty, tabliczka tytulu, litery i ikony przyciskow.
# Plugin sklada je w tytule okna (pl.zadymacore.gui.GuiPicture), wiec kazde menu dostaje pola tylko tam, gdzie cos jest.
import os
from PIL import Image, ImageDraw
FONT = 'src/assets/zadyma/textures/font/'; ITEM = 'src/assets/zadyma/textures/item/'
OBRYS, JASNY, TLO, CIEMNY = (24, 24, 24, 255), (244, 244, 244, 255), (198, 198, 198, 255), (85, 85, 85, 255)
ZIELEN = ((150, 205, 142), (104, 170, 98), (64, 116, 62))
CZERWIEN = ((226, 146, 138), (194, 92, 84), (134, 54, 50))
nowy = lambda w, h: Image.new('RGBA', (w, h), (0, 0, 0, 0))

def pole(d, x, y, cien=(56, 56, 56), srodek=(139, 139, 139), swiatlo=(244, 244, 244)):
    """Zaglebione pole 18x18 jak w grze; zielone i czerwone to przyciski."""
    d.rectangle((x, y, x + 17, y + 17), fill=srodek)
    d.line((x, y, x + 16, y), fill=cien); d.line((x, y, x, y + 16), fill=cien)
    d.line((x + 1, y + 17, x + 17, y + 17), fill=swiatlo); d.line((x + 17, y + 1, x + 17, y + 17), fill=swiatlo)

def przycisk(jasny, tlo, ciemny):
    """Wypukly przycisk 18x18 w stylu tabliczki tytulu."""
    im = nowy(18, 18); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 17, 17), fill=OBRYS); d.rectangle((1, 1, 16, 16), fill=tlo)
    d.line((1, 1, 15, 1), fill=jasny); d.line((1, 1, 1, 15), fill=jasny)
    d.rectangle((2, 15, 16, 16), fill=ciemny); d.line((16, 2, 16, 16), fill=ciemny)
    return im

def plyta(w, h):
    """Wypukla szara plyta: czarny obrys, jasna gora i lewa strona, ciemny dol i prawa."""
    im = nowy(w, h); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, w - 1, h - 1), fill=OBRYS); d.rectangle((1, 1, w - 2, h - 2), fill=TLO)
    d.rectangle((1, 1, w - 4, 2), fill=JASNY); d.rectangle((1, 1, 2, h - 4), fill=JASNY)
    d.rectangle((3, h - 3, w - 2, h - 2), fill=CIEMNY); d.rectangle((w - 3, 3, w - 2, h - 2), fill=CIEMNY)
    for x, y in ((0, 0), (1, 0), (0, 1), (w - 1, 0), (w - 2, 0), (w - 1, 1), (0, h - 1), (1, h - 1), (0, h - 2), (w - 1, h - 1), (w - 2, h - 1), (w - 1, h - 2)): im.putpixel((x, y), (0, 0, 0, 0))
    for x, y in ((1, 1), (w - 2, 1), (1, h - 2), (w - 2, h - 2)): im.putpixel((x, y), OBRYS)
    return im

def okno(rows):
    im = plyta(176, 114 + rows * 18); d = ImageDraw.Draw(im); inv = rows * 18 + 30
    for x, y in ((0, 0), (1, 0), (0, 1), (175, 0), (174, 0), (175, 1)): im.putpixel((x, y), (0, 0, 0, 0))
    for r in range(3):
        for c in range(9): pole(d, 7 + c * 18, inv + r * 18)
    for c in range(9): pole(d, 7 + c * 18, inv + 58)
    return im

def tabliczka():
    """Lewy koniec, srodek (jedna kolumna) i prawy koniec; 17 px w obrazku 24, bo znak musi siegac nad okno."""
    p = plyta(40, 17); k = nowy(40, 24); k.paste(p, (0, 0))
    return k.crop((0, 0, 10, 24)), k.crop((20, 0, 21, 24)), k.crop((30, 0, 40, 24))

LITERY = {
 'A': '.###.|#...#|#####|#...#|#...#',
 'B': '####.|#...#|####.|#...#|####.',
 'C': '.####|#....|#....|#....|.####',
 'D': '####.|#...#|#...#|#...#|####.',
 'E': '#####|#....|####.|#....|#####',
 'F': '#####|#....|####.|#....|#....',
 'G': '.####|#....|#..##|#...#|.####',
 'H': '#...#|#...#|#####|#...#|#...#',
 'I': '###|.#.|.#.|.#.|###',
 'J': '..###|....#|....#|#...#|.###.',
 'K': '#...#|#..#.|###..|#..#.|#...#',
 'L': '#....|#....|#....|#....|#####',
 'M': '#...#|##.##|#.#.#|#...#|#...#',
 'N': '#...#|##..#|#.#.#|#..##|#...#',
 'O': '.###.|#...#|#...#|#...#|.###.',
 'P': '####.|#...#|####.|#....|#....',
 'Q': '.###.|#...#|#.#.#|#..#.|.##.#',
 'R': '####.|#...#|####.|#..#.|#...#',
 'S': '.####|#....|.###.|....#|####.',
 'T': '#####|..#..|..#..|..#..|..#..',
 'U': '#...#|#...#|#...#|#...#|.###.',
 'V': '#...#|#...#|#...#|.#.#.|..#..',
 'W': '#...#|#...#|#.#.#|##.##|#...#',
 'X': '#...#|.#.#.|..#..|.#.#.|#...#',
 'Y': '#...#|.#.#.|..#..|..#..|..#..',
 'Z': '#####|...#.|..#..|.#...|#####',
 '0': '.###.|#..##|#.#.#|##..#|.###.',
 '1': '.#.|##.|.#.|.#.|###',
 '2': '####.|....#|.###.|#....|#####',
 '3': '####.|....#|.###.|....#|####.',
 '4': '#...#|#...#|#####|....#|....#',
 '5': '#####|#....|####.|....#|####.',
 '6': '.###.|#....|####.|#...#|.###.',
 '7': '#####|....#|...#.|..#..|..#..',
 '8': '.###.|#...#|.###.|#...#|.###.',
 '9': '.###.|#...#|.####|....#|.###.',
 '#': '.#.#.|#####|.#.#.|#####|.#.#.',
 '/': '...#|..#.|..#.|.#..|#...',
 '(': '.#|#.|#.|#.|.#',
 ')': '#.|.#|.#|.#|#.',
 '-': '...|...|###|...|...',
 '.': '.|.|.|.|#',
 ':': '.|#|.|#|.',
 ',': '..|..|..|.#|#.',
 '>': '#..#..|.#..#.|..#..#|.#..#.|#..#..',
 '+': '..#..|..#..|#####|..#..|..#..',
}
IKONY = {   # znak wytloczony w przycisku: (kolor przycisku, wzor)
 'potwierdz': (ZIELEN, '.........#|........##|.......##.|#.....##..|##...##...|.##.##....|..###.....|...#......'),
 'anuluj': (CZERWIEN, '#......#|##....##|.##..##.|..####..|..####..|.##..##.|##....##|#......#'),
 'plus': (ZIELEN, '...##...|...##...|...##...|########|########|...##...|...##...|...##...'), 'minus': (CZERWIEN, '########|########'),
 'start': (ZIELEN, '##.....|####...|######.|#######|#######|######.|####...|##.....'),
 'szybko': (ZIELEN, '#....#....|##...##...|###..###..|####.####.|####.####.|###..###..|##...##...|#....#....'),
 'dalej': (None, '....##...|.....##..|......##.|#########|#########|......##.|.....##..|....##...'),
}
def ikona(wzor, kolor=None):
    """Ciemny znak z jasna krawedzia pod spodem, jak wyciety w przycisku."""
    znak, swiatlo = ((40, 40, 40, 255), (200, 200, 200, 255)) if kolor is None else (tuple(c * 45 // 100 for c in kolor[2]) + (255,), kolor[0] + (255,))
    r = wzor.split('|'); im = nowy(16, 16); ox, oy = (16 - len(r[0])) // 2, (15 - len(r)) // 2
    for dy, k in ((1, swiatlo), (0, znak)):
        for y, l in enumerate(r):
            for x, c in enumerate(l):
                if c == '#': im.putpixel((ox + x, oy + y + dy), k)
    return im

def rysuj():
    for f in (FONT, ITEM): os.makedirs(f, exist_ok=True)
    okno(5).save(FONT + 'okno5.png'); okno(6).save(FONT + 'okno6.png')
    p = nowy(18, 18); pole(ImageDraw.Draw(p), 0, 0); p.save(FONT + 'pole.png')
    przycisk(*ZIELEN).save(FONT + 'pole_zielone.png'); przycisk(*CZERWIEN).save(FONT + 'pole_czerwone.png')
    l, s, r = tabliczka(); l.save(FONT + 'tab_lewy.png'); r.save(FONT + 'tab_prawy.png')
    for k in range(8): s.resize((2 ** k, 24), 0).save(FONT + f'tab_{2 ** k}.png')
    ark = nowy(8 * 16, 16 * ((len(LITERY) + 15) // 16))   # litera 5 px + pusty dol, zeby tytul stal na krawedzi okna
    for i, (c, w) in enumerate(LITERY.items()):
        for y, l in enumerate(w.split('|')):
            for x, z in enumerate(l):
                if z == '#': ark.putpixel((i % 16 * 8 + x, i // 16 * 16 + y), (64, 64, 64, 255))
    ark.save(FONT + 'litery.png')
    for n, (kolor, wzor) in IKONY.items(): ikona(wzor, kolor).save(ITEM + n + '.png')
    ikona(IKONY['dalej'][1]).transpose(Image.FLIP_LEFT_RIGHT).save(ITEM + 'wstecz.png')
    return list(LITERY), sorted(list(IKONY) + ['wstecz'])
if __name__ == '__main__': rysuj()
