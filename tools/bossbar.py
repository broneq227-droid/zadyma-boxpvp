# Wlasne paski eventow na bossbarach gry (182x5). Kazdy event ma swoj kolor, ktorego nie uzywa nic innego w trybie:
# rozowy = piniata, niebieski = gwiazdy, zielony = bloki, fioletowy = KOTH, bialy = zabojstwa, zolty = godzina kowala (i zolte paski AFK). Uruchamia je build.py.
import os, random
from PIL import Image
W, H = 182, 5
rgb = lambda c: tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
mix = lambda a, b, k: tuple(round(x + (y - x) * k) for x, y in zip(a, b))
WHITE, BLACK = (255, 255, 255), (0, 0, 0)
def ramp(stops, t):
    n = len(stops) - 1; i = min(int(t * n), n - 1); return mix(rgb(stops[i]), rgb(stops[i + 1]), t * n - i)
def paint(pixel):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for x in range(W):
        for y in range(H):
            if x in (0, W - 1) and y in (0, H - 1): continue  # zaokraglone rogi
            im.putpixel((x, y), pixel(x, y, y in (0, H - 1) or x in (0, W - 1)) + (255,))
    return im
def shine(c, y): return mix(c, WHITE, .35) if y == 1 else mix(c, BLACK, .22) if y == 3 else c

def pinata(full):  # cukierkowe skosy w teczy
    def pixel(x, y, edge):
        c = ramp(['FF4F9A', 'FF8A3D', 'FFD93B', '5FE36A', '45C8FF', 'B06BFF'], x / (W - 1)); stripe = (x + y) % 10 < 4
        if full: return mix(c, BLACK, .55) if edge else mix(c, WHITE, (.55 if stripe else .18) if y == 1 else (.32 if stripe else 0)) if y < 3 else mix(c, BLACK, .06 if stripe else .24)
        return rgb('14091C') if edge else mix(rgb('2A1638'), c, .16 if stripe else .06)
    return paint(pixel)
def stars(full):  # nocne niebo z gwiazdami, jasniejsze ku koncowi
    r = random.Random(5); big = {(x + r.randrange(-3, 4), 2) for x in range(9, W - 6, 17)}; small = {(r.randrange(2, W - 2), r.choice((1, 3))) for _ in range(34)}
    def pixel(x, y, edge):
        c = ramp(['2A2F9E', '3E5BFF', '6FA0FF', 'BFD2FF'], x / (W - 1))
        near = any(abs(x - a) + abs(y - b) == 1 for a, b in big)
        if edge: return mix(c, BLACK, .6) if full else rgb('080A1E')
        if full: return WHITE if (x, y) in big else mix(c, WHITE, .65) if near else mix(c, WHITE, .8) if (x, y) in small else shine(c, y)
        base = rgb('12163A'); return mix(base, WHITE, .35) if (x, y) in big else mix(base, WHITE, .14) if near or (x, y) in small else base
    return paint(pixel)
def blocks(full):  # klocki w kolorach rud z generatorow
    ores = ['3B3F4A', 'E3E7EC', '2F62D9', 'E02A1C', 'FFD23B', '4FE6DE', '25D366']; size = 9
    def pixel(x, y, edge):
        i, k = (x - 1) // size, (x - 1) % size; c = rgb(ores[i % len(ores)])
        if y in (0, H - 1) or x in (0, W - 1): return mix(c, BLACK, .6) if full else rgb('0E1310')
        if k == size - 1: return mix(c, BLACK, .5) if full else rgb('0E1310')
        if full: return mix(c, WHITE, .5) if y == 1 or k == 0 else mix(c, BLACK, .25) if y == 3 or k == size - 2 else c
        return mix(rgb('1B231E'), c, .13)
    return paint(pixel)
def koth(full):  # zloto z zabkami korony i czerwonym aksamitem w tle
    def pixel(x, y, edge):
        k = abs((x % 12) - 6); tooth = y >= 1 + (k + 1) // 2  # zabki co 12 pikseli
        gold = ramp(['FFB01E', 'FFE27A', 'FFC42E', 'FFF0A8', 'FFB01E'], x / (W - 1))
        if edge: return rgb('5A2A05') if full else rgb('1C060A')
        if full: return shine(gold, y) if tooth else mix(rgb('C4162A'), BLACK, .1 if y == 1 else .25)
        return mix(rgb('3A0D16'), gold, .16) if tooth else rgb('2A0910')
    return paint(pixel)
def kills(full):  # czerwien z cieciami mieczem
    def pixel(x, y, edge):
        c = ramp(['8E0A14', 'E01325', 'FF3A3A', 'E01325'], x / (W - 1)); cut = (x - 2 * y) % 23; slash = cut in (0, 1); shade = cut == 2
        if edge: return mix(c, BLACK, .65) if full else rgb('140406')
        if full: return mix(c, WHITE, .85) if slash else mix(c, BLACK, .45) if shade else shine(c, y)
        return mix(rgb('2B0A0E'), WHITE, .2) if slash else rgb('2B0A0E')
    return paint(pixel)
def forge(full):  # rozgrzane zelazo z iskrami i sladami mlota
    r = random.Random(9); sparks = {(r.randrange(3, W - 3), r.choice((1, 2, 3))) for _ in range(30)}
    def pixel(x, y, edge):
        c = ramp(['B8260A', 'FF5A12', 'FFA31F', 'FFE36B'], x / (W - 1)); dent = x % 14 in (0, 1)
        if edge: return mix(c, BLACK, .68) if full else rgb('0F0D0C')
        if full: return mix(c, WHITE, .75) if (x, y) in sparks else mix(c, BLACK, .2) if dent and y > 1 else shine(c, y)
        return mix(rgb('2B2724'), c, .3) if (x, y) in sparks else rgb('1F1C1A') if dent else mix(rgb('2B2724'), WHITE, .08 if y == 1 else 0)
    return paint(pixel)
BARS = {'yellow': forge, 'pink': pinata, 'blue': stars, 'green': blocks, 'purple': koth, 'white': kills}
def build():
    D = 'src/assets/minecraft/textures/gui/sprites/boss_bar/'; os.makedirs(D, exist_ok=True)
    for color, draw in BARS.items(): draw(True).save(f'{D}{color}_progress.png'); draw(False).save(f'{D}{color}_background.png')
