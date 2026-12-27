# Kolorowe tlo pod nagroda ze skrzynki: fioletowe (mala szansa) i zlote z przeblyskiem (Big Win). Uruchamia je build.py na koncu,
# bo owija tez przedmioty z tej paczki. przedmioty.txt = "przedmiot model" z gry; plugin dostaje spis gotowych jako rzadkie-modele.txt.
import json, os, math
from PIL import Image
A = 'src/assets/zadyma/'
TRIMS = ('quartz', 'iron', 'netherite', 'redstone', 'copper', 'gold', 'emerald', 'diamond', 'lapis', 'amethyst', 'resin')
model = lambda m, **k: {'type': 'minecraft:model', 'model': m, **k}
mix = lambda a, b, k: tuple(round(x + (y - x) * max(0, min(1, k))) for x, y in zip(a, b))
rgb = lambda c: tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))

def plate(center, edge, line, shine=None):
    im = Image.new('RGBA', (16, 16))
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 7.5) / 10.6
            c = line if x in (0, 15) or y in (0, 15) else mix(center, edge, d * 1.25)
            if shine is not None:
                near = abs(x + y - shine)
                if near < 3.2: c = mix(c, (255, 255, 255), .75 - near * .2)
            im.putpixel((x, y), c + (255,))
    return im

def armor(kind, piece):
    base = f'minecraft:item/{kind}_{piece}'
    return {'type': 'minecraft:select', 'property': 'minecraft:trim_material', 'cases': [{'when': f'minecraft:{t}', 'model': model(f'{base}_{t}_trim')} for t in TRIMS], 'fallback': model(base)}

def build():
    plate(rgb('B66BFF'), rgb('4A1D86'), rgb('D9A8FF')).save(f'{A}textures/item/tlo_rzadkie.png')
    frames = 16; strip = Image.new('RGBA', (16, 16 * frames))
    for f in range(frames): strip.paste(plate(rgb('FFD84A'), rgb('B56A08'), rgb('FFF0A0'), f * 4 - 6), (0, 16 * f))
    strip.save(f'{A}textures/item/tlo_bigwin.png'); json.dump({'animation': {'frametime': 2}}, open(f'{A}textures/item/tlo_bigwin.png.mcmeta', 'w'))
    hidden = {'scale': [.001] * 3}
    for n in ('rzadkie', 'bigwin'):
        # tylko w oknach i daleko za przedmiotem, zeby nie wchodzilo w bloki 3D
        json.dump({'gui_light': 'front', 'textures': {'0': f'zadyma:item/tlo_{n}', 'particle': f'zadyma:item/tlo_{n}'}, 'elements': [{'from': [0, 0, 7.9], 'to': [16, 16, 8], 'faces': {'south': {'uv': [0, 0, 16, 16], 'texture': '#0'}}}],
                   'display': {'gui': {'translation': [0, 0, -32]}, **{k: hidden for k in ('ground', 'fixed', 'head', 'thirdperson_righthand', 'firstperson_righthand')}}}, open(f'{A}models/item/tlo_{n}.json', 'w'))
    back = {'type': 'minecraft:condition', 'property': 'minecraft:custom_model_data', 'on_true': model('zadyma:item/tlo_bigwin'), 'on_false': model('zadyma:item/tlo_rzadkie')}
    looks = {}
    for row in open('tools/przedmioty.txt').read().split('\n'):
        if row: name, m = row.split(' '); looks[name] = model('minecraft:' + m)
    for kind in ('iron', 'golden', 'diamond', 'netherite', 'chainmail'):
        for piece in ('helmet', 'chestplate', 'leggings', 'boots'): looks[f'{kind}_{piece}'] = armor(kind, piece)
    looks['elytra'] = model('minecraft:item/elytra'); looks['bow'] = model('minecraft:item/bow')
    looks['player_head'] = {'type': 'minecraft:special', 'base': 'minecraft:item/template_skull', 'model': {'type': 'minecraft:player_head'}}
    for n in ('potion', 'splash_potion', 'lingering_potion'): looks[n] = model(f'minecraft:item/{n}', tints=[{'type': 'minecraft:potion', 'default': -13083194}])
    for folder, prefix in (('src/assets/minecraft/items', ''), (f'{A}items', 'zadyma_')):
        for f in sorted(os.listdir(folder)):
            if f.endswith('.json'): looks[prefix + f[:-5]] = json.load(open(f'{folder}/{f}'))['model']
    out = f'{A}items/rzadkie'; os.makedirs(out, exist_ok=True)
    for f in os.listdir(out):
        if f[:-5] not in looks: os.remove(f'{out}/{f}')
    for name, look in looks.items(): json.dump({'model': {'type': 'minecraft:composite', 'models': [back, look]}}, open(f'{out}/{name}.json', 'w'), separators=(',', ':'))
    open('tools/rzadkie-modele.txt', 'w').write('\n'.join(sorted(looks)) + '\n')
