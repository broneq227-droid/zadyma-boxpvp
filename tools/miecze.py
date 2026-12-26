# Ozdoby mieczy: kolorowa smuga na ostrzu i kamienie w jelcu, nakladane na zwykly diamentowy miecz z gry. Uruchamia je build.py.
import json, math, os
from PIL import Image
COLORS = {'quartz': 'EFE3D6', 'iron': 'D5DDDD', 'netherite': '4A4548', 'redstone': 'F0301A', 'copper': 'D0764F', 'gold': 'FFD93B',
          'emerald': '18E065', 'lapis': '2F6BE0', 'amethyst': 'B468F0', 'resin': 'FF8A1F'}
BLADE = [(13, 2), (12, 3), (11, 4), (10, 5), (9, 6), (8, 7), (7, 8)]
GEMS = [(3, 7), (4, 8), (9, 12), (7, 11), (1, 14)]
def shade(c, k):
    v = [int(c[i:i + 2], 16) for i in (0, 2, 4)]
    return tuple(round(x + (255 - x) * k) if k > 0 else round(x * (1 + k)) for x in v) + (255,)
def draw(c):
    im = Image.new('RGBA', (16, 16), (0, 0, 0, 0))
    for i, p in enumerate(BLADE): im.putpixel(p, shade(c, .35 if i % 3 == 0 else 0 if i % 3 == 1 else -.18))
    for x, y in ((12, 2), (10, 4), (8, 6)): im.putpixel((x, y), shade(c, .5))  # jasne naciecia na krawedzi
    for i, p in enumerate(GEMS): im.putpixel(p, shade(c, .25 if i in (0, 2) else -.1))
    return im
# Mini miecze do /txt: diamentowe, inny kolor na kazdym poziomie (zblizony do koloru setu)
MINI = {'quartz': 'EFE3D6', 'amethyst': 'B468F0', 'gold': 'FFC21F', 'emerald': '18E065', 'netherite': '4A4548', 'redstone': 'F0301A', 'lapis': '2F6BE0',
        'lime': 'B4FF2E', 'orange': 'FF7A1A', 'rose': 'FF4F7B', 'pink': 'FF9BEC', 'crimson': 'A01028', 'lemon': 'FFF780', 'violet': '6A22FF'}
# Zdobione miecze na poziomy 8-14 w /txt: rodzaj i kolor setu
FANCY = (('iron', 'emerald'), ('golden', 'quartz'), ('diamond', 'redstone'), ('golden', 'amethyst'), ('netherite', 'redstone'), ('netherite', 'gold'), ('netherite', 'amethyst'))
# Mini miecz: ulozenie z minecraft:item/handheld, mniejsza skala i przesuniecie tak, zeby rekojesc zostala w dloni.
def small(z, move, big, scale):
    a = math.radians(225 + z); r = 5 * math.sqrt(2) * (big - scale)
    return [round(v, 2) for v in (move[0], move[1] + r * math.sin(a), move[2] + r * math.cos(a))]
def mini_display():
    third, first = small(55, (0, 4, .5), .85, .45), small(25, (1.13, 3.2, 1.13), .68, .38); d = {}
    for side, k in (('righthand', 1), ('lefthand', -1)):
        d['thirdperson_' + side] = {'rotation': [0, -90 * k, 55 * k], 'translation': third, 'scale': [.45] * 3}
        d['firstperson_' + side] = {'rotation': [0, -90 * k, 25 * k], 'translation': first, 'scale': [.38] * 3}
    return {**d, 'gui': {'scale': [.6] * 3}, 'ground': {'translation': [0, 2, 0], 'scale': [.3] * 3}}
def build():
    A = 'src/assets/zadyma/'
    for d in (A + 'textures/item', A + 'models/item', 'src/assets/minecraft/items'): os.makedirs(d, exist_ok=True)
    model = lambda m: {'type': 'minecraft:model', 'model': m}
    save = lambda n, m: json.dump(m, open(f'{A}models/item/{n}.json', 'w'))
    select = lambda index, cases, other: {'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'index': index,
                                          'cases': [{'when': w, 'model': m} for w, m in cases], 'fallback': other}
    small_one = {'parent': 'minecraft:item/handheld', 'display': mini_display()}
    for n, c in MINI.items():
        draw(c).save(f'{A}textures/item/mini_{n}.png')
        save('mini_' + n, {**small_one, 'textures': {'layer0': 'minecraft:item/diamond_sword', 'layer1': f'zadyma:item/mini_{n}'}})
    for n, c in COLORS.items():
        draw(c).save(f'{A}textures/item/miecz_{n}.png')
        save(f'miecz_{n}', {'parent': 'minecraft:item/handheld', 'textures': {'layer0': 'minecraft:item/diamond_sword', 'layer1': f'zadyma:item/miecz_{n}'}})
    looks = ['mini_' + n for n in MINI]
    for kind, color in FANCY:
        layers = {'textures': {'layer0': f'minecraft:item/{kind}_sword', 'layer1': f'zadyma:item/miecz_{color}'}}
        save(f'{kind}_{color}', {'parent': 'minecraft:item/handheld', **layers})
        looks.append(f'{kind}_{color}')
    # napis 0 = kolor setu, napis 1 = wyglad z /txt
    normal = select(0, [(f'miecz_{n}', model(f'zadyma:item/miecz_{n}')) for n in COLORS], model('minecraft:item/diamond_sword'))
    cases = [('diamond_sword', model('minecraft:item/diamond_sword'))] + [(n, model(f'zadyma:item/{n}')) for n in looks]  # czysty diament, bez ozdoby setu
    json.dump({'model': select(1, cases, normal)}, open('src/assets/minecraft/items/diamond_sword.json', 'w'), indent=1)
