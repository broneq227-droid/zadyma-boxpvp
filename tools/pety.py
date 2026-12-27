# Pety z /szafka: wlasne zwierzece glowki (szescian 8x8 pikseli na sciane) z dodatkami 3D, przod w strone polnocy (-z).
# Uruchamia je build.py przed rzadkie.py. Przedmiotem jest glowa gracza, wiec bez paczki widac zwykla glowe.
import json, random
from PIL import Image
A = 'src/assets/zadyma/'
rgb = lambda c: tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))
LO, HI = 2, 14
# nazwa: kolory, przod, (gora, bok, tyl) = kolor albo 8 wierszy, dodatki (od, do, kolor)
PETS = {
    'kret': ({'f': '6A513E', 'g': '836650', 'n': 'F2A0A8', 'k': '16110E', 'w': 'FFFFFF', 'h': 'FFC928', 'H': 'E09A12', 'l': 'FFF9D6'},
             'ffffffff ffffffff ffffffff fkkffkkf fkwffwkf fggnnggf fggwwggf ffffffff', ('f', 'f', 'f'),
             [((1.5, 10.4, 1.5), (14.5, 15.4, 14.5), 'h'), ((3.5, 15.2, 3.5), (12.5, 16.6, 12.5), 'h'), ((.8, 10, -.8), (15.2, 11.2, 15.2), 'H'), ((6.2, 11.2, -.2), (9.8, 14.6, 1.8), 'l'), ((6.2, 4.4, .4), (9.8, 6.8, 2.2), 'n')]),
    'zolw': ({'p': '7CCB68', 'P': '5FAE50', 'k': '15230F', 'w': 'FFFFFF', 'r': 'F29A8E', 's': '3F8F4C', 'S': '2B6636', 'b': 'D9C27A'},
             'pppppppp pppppppp pwkppkwp pkkppkkp pppppppp prpppprp ppkkkkpp PPPPPPPP', ('p', 'p', 'p'),
             [((1, 7, 6), (15, 15.4, 15.6), 'S'), ((2.4, 15.2, 7.2), (13.6, 17, 14.6), 's'), ((2.4, 8.4, 15.4), (13.6, 14.2, 16.8), 's'), ((.6, 6.4, 5.4), (15.4, 7.8, 16), 'b')]),
    'lis': ({'o': 'EB7B30', 'O': 'C95F1E', 'w': 'FBF3E8', 'k': '231712', 'b': '4A2A1C', 'W': 'FFFFFF'},
            'oooooooo oooooooo oooooooo oWkookWo owwoowwo wwwwwwww wwwwwwww wwwwwwww', ('o', 'oooooooo oooooooo oooooooo oooooooo oooooooo oooooooo wwwooooo wwwwoooo', 'o'),
            [((2, 13.8, 5), (6.2, 18.6, 8), 'O'), ((9.8, 13.8, 5), (14, 18.6, 8), 'O'), ((3, 13.8, 4.6), (5.2, 17, 5.2), 'b'), ((10.8, 13.8, 4.6), (13, 17, 5.2), 'b'), ((5, 2.6, -1), (11, 6.4, 2.2), 'w'), ((6.8, 5.4, -1.6), (9.2, 7.2, -.6), 'k')]),
    'sowa': ({'b': '8F6F4D', 'B': '6C5136', 'c': 'EFE0C2', 'y': 'FFC933', 'k': '1A130D', 'o': 'F08A1E'},
             'bBbbbbBb BccbbccB cyyccyyc cykccykc cyyccyyc bccooccb bBccccBb bbBBBBbb', ('b', 'bbbbbbbb bbBbbbBb bbbbbbbb bBbbbBbb bbbbbbbb bbBbbbBb bbbbbbbb BBBBBBBB', 'b'),
             [((2, 13.8, 4), (5.4, 17.4, 7), 'B'), ((10.6, 13.8, 4), (14, 17.4, 7), 'B'), ((6.8, 5.6, .4), (9.2, 8.4, 2.2), 'o'), ((-.6, 3, 5), (2.2, 11, 13), 'B'), ((13.8, 3, 5), (16.6, 11, 13), 'B')]),
    'pszczola': ({'y': 'FFCB2E', 'Y': 'FFE07A', 'k': '2B1B10', 'w': 'FFFFFF', 'r': 'FF9B8F', 'v': 'E6F7FF', 'V': 'BFE6FA'},
                 'YYYYYYYY yyyyyyyy ywkyykwy ykkyykky yyyyyyyy yryyyyry yyykkyyy yyyyyyyy', ('kkkkkkkk kkkkkkkk yyyyyyyy yyyyyyyy kkkkkkkk kkkkkkkk yyyyyyyy yyyyyyyy', 'yykkyykk ' * 7 + 'yykkyykk', 'k'),
                 [((4, 13.8, 3), (5.4, 17.4, 4.4), 'k'), ((10.6, 13.8, 3), (12, 17.4, 4.4), 'k'), ((3.6, 17, 2.6), (5.8, 19, 4.8), 'k'), ((10.2, 17, 2.6), (12.4, 19, 4.8), 'k'), ((-5, 11.4, 6), (2.4, 12.6, 13), 'v'), ((13.6, 11.4, 6), (21, 12.6, 13), 'v'), ((-3, 9.4, 9), (2.4, 10.4, 14), 'V'), ((13.6, 9.4, 9), (19, 10.4, 14), 'V')]),
    'wilk': ({'g': '8492A6', 'G': '5E6A7D', 'l': 'E3EEF8', 'k': '14161C', 'e': '5FD8FF', 'i': 'BDEFFF', 'I': '7CCBEE'},
             'GGGGGGGG GGggggGG gggggggg gekggkeg ggllllgg gllllllg gllllllg GllllllG', ('G', 'GGgggggg GGgggggg gggggggg gggggggg gggggggg gggggggg gggggggg GGGGGGGG', 'g'),
             [((2, 13.8, 6), (5.6, 18, 8.6), 'G'), ((10.4, 13.8, 6), (14, 18, 8.6), 'G'), ((4.8, 3, -1.4), (11.2, 7, 2.2), 'l'), ((6.6, 5.8, -2), (9.4, 7.6, -1), 'k'), ((6.8, 13.8, 2.6), (9.2, 19, 5), 'i'), ((4.8, 13.8, 3), (6.8, 16.4, 5), 'I'), ((9.2, 13.8, 3), (11.2, 16.4, 5), 'I')]),
    'smok': ({'p': '7F45E6', 'P': '55249E', 'w': 'BF96FF', 'e': '7CFFB2', 'k': '120A22', 'h': 'FFE27A', 'm': 'A46BFF'},
             'pPppppPp pppppppp peeppeep pekppkep pppppppp pwwwwwwp wwwwwwww wwwwwwww', ('p', 'pppppppp pPpppPpp pppppppp pppPpppp pppppppp pPpppPpp pppppppp PPPPPPPP', 'p'),
             [((2.6, 13.8, 6), (5, 19.4, 8.4), 'h'), ((11, 13.8, 6), (13.4, 19.4, 8.4), 'h'), ((7.2, 13.8, 4), (8.8, 16.6, 13), 'P'), ((4, 2.4, -1.4), (12, 6.2, 2.2), 'w'), ((5, 5.2, -1.8), (6.4, 6.4, -1), 'k'), ((9.6, 5.2, -1.8), (11, 6.4, -1), 'k'),
              ((-6, 10, 9), (2.2, 11.4, 10.6), 'P'), ((-6, 5.4, 9.4), (2.2, 10.2, 10.2), 'm'), ((13.8, 10, 9), (22, 11.4, 10.6), 'P'), ((13.8, 5.4, 9.4), (22, 10.2, 10.2), 'm')])}

def build():
    cases = []
    for name, (colors, front, (top, side, back), extra) in PETS.items():
        im = Image.new('RGBA', (32, 32), (0, 0, 0, 0)); rnd = random.Random(name); keys = list(colors)
        def dot(x, y, c, soft=.035): im.putpixel((x, y), tuple(max(0, min(255, round(v * rnd.uniform(1 - soft, 1 + soft)))) for v in rgb(colors[c])) + (255,))
        grid = lambda art: art.split() if ' ' in art else [art * 8] * 8
        for (ox, oy), art in (((0, 0), front), ((8, 0), back), ((16, 0), side), ((0, 8), top), ((8, 8), back)):
            rows = grid(art); assert len(rows) == 8 and all(len(r) == 8 for r in rows), (name, rows)
            for y in range(8):
                for x in range(8):
                    dot(ox + x, oy + y, rows[y][x])
                    if ox == 16: im.putpixel((24 + 7 - x, y), im.getpixel((16 + x, y)))  # drugi bok to lustro pierwszego
        for i in range(len(keys)):  # jednolite pola 4x4 na dodatki
            for y in range(4):
                for x in range(4): dot(i % 8 * 4 + x, 16 + i // 8 * 4 + y, keys[i], .05)
        im.save(f'{A}textures/item/pet_{name}.png')
        uv = lambda x, y, w=4, h=4: [x, y, x + w, y + h]
        face = lambda box: {'uv': box, 'texture': '#0'}
        # bok wschodni i zachodni patrza na siebie, wiec przod jest po przeciwnych stronach obrazka
        elements = [{'from': [LO] * 3, 'to': [HI] * 3, 'faces': {'north': face(uv(0, 0)), 'south': face(uv(4, 0)), 'west': face(uv(8, 0)), 'east': face(uv(12, 0)), 'up': face(uv(0, 4)), 'down': face(uv(4, 4))}}]
        for a, b, c in extra:
            i = keys.index(c); u, v = i % 8 * 2, 8 + i // 8 * 2
            elements.append({'from': list(a), 'to': list(b), 'faces': {f: face([u, v, u + 2, v + 2]) for f in ('north', 'south', 'east', 'west', 'up', 'down')}})
        json.dump({'textures': {'0': f'zadyma:item/pet_{name}', 'particle': f'zadyma:item/pet_{name}'}, 'elements': elements,
                   'display': {'gui': {'rotation': [22, 212, 0], 'translation': [0, -.8, 0], 'scale': [.72] * 3}, 'ground': {'translation': [0, 3, 0], 'scale': [.45] * 3}, 'fixed': {'scale': [.6] * 3},
                               'thirdperson_righthand': {'translation': [0, 2, 1], 'scale': [.4] * 3}, 'firstperson_righthand': {'rotation': [0, 200, 0], 'translation': [0, 3, 0], 'scale': [.45] * 3}}}, open(f'{A}models/item/pet_{name}.json', 'w'))
        cases.append({'when': f'pet_{name}', 'model': {'type': 'minecraft:model', 'model': f'zadyma:item/pet_{name}'}})
    skull = {'type': 'minecraft:special', 'base': 'minecraft:item/template_skull', 'model': {'type': 'minecraft:player_head'}}
    json.dump({'model': {'type': 'minecraft:select', 'property': 'minecraft:custom_model_data', 'cases': cases, 'fallback': skull}}, open('src/assets/minecraft/items/player_head.json', 'w'), indent=1)
