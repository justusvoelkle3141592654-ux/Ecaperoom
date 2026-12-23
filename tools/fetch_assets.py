"""Lädt CC0-Texturen und -Modelle von Poly Haven nach .cache/ph und bereitet Texturen als WebP auf.
Aufruf: python tools/fetch_assets.py   (benötigt Pillow)"""
import json, os, sys, urllib.request, concurrent.futures as cf
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, '.cache/ph'); A = os.path.join(ROOT, 'public/assets')
TEX = """marble_01 granite_tile_03 rosewood_veneer1 lacquered_cherry_wood white_plaster_02 metal_plate_02
blue_metal_plate green_metal_rust brown_leather velour_velvet old_wooden_floor_02 interior_tiles
large_floor_tiles_02 seaworn_stone_tiles rust_coarse_01 floor_tiles_06 wood_table_worn long_white_tiles
leafy_grass mossy_rock palm_tree_bark slate_floor_02 herringbone_parquet quatrefoil_jacquard_fabric marble_mosaic_tiles coral_ground_02 old_mosaic_floor marble_tiles rock_face_03""".split()
MODELS = """ArmChair_01 Sofa_01 Chandelier_02 Chandelier_03 lantern_chandelier_01 vintage_suitcase mantel_clock_01
vintage_grandfather_clock_01 potted_plant_01 potted_plant_02 vintage_cabinet_01 vintage_wooden_drawer_01
vintage_radio_transceiver bronze_whale_statue bronze_ray_statue hand_truck painted_wooden_bench brass_vase_01 WoodenTable_01
industrial_wall_sconce vintage_oil_lamp industrial_pipe_lamp wooden_bookshelf_worn Lantern_01 lifebuoy bench_vice_01
wooden_crate_01 wooden_crate_02 Barrel_01 metal_toolbox pipe_wrench adjustable_wrench cross_pein_hammer screwdrivers_02
small_oil_can_01 Megaphone_01 tea_set_01 fancy_picture_frame_01 hanging_picture_frame_01 decorative_book_set_01
book_encyclopedia_set_01 vintage_telephone_wall_clock seadogs_compass magnifying_glass_01 side_table_01 dining_chair_02
marble_bust_01 brass_candleholders fern_02 calathea_orbifolia_01 Camera_01 treasure_chest wine_barrel_01 round_wooden_table_01
anthurium_botany_01 shrub_03 shrub_sorrel_01 flower_empodium planter_box_01 planter_pot_clay ceramic_pot watering_can_metal_01 wicker_basket_01
pachira_aquatica_01 rock_07 rock_09 rock_face_01 weed_plant_02 potted_plant_04 garden_gloves_01 trowel_01 wooden_stool_01 wooden_bucket_01 vintage_microscope
Ukulele_01 throw_pillows_01 ornate_mirror_01 brass_goblets Ottoman_01 GothicCommode_01 chess_set binoculars lambis_shell gothic_statue standing_chalkboard_01
moon_rock_01 moon_rock_04 vintage_pocket_watch lion_head horse_statue_01 dutch_ship_medium filmstrip_projector_8mm projector_screen binder_notebook WoodenTable_03
vintage_video_camera gothic_coffee_table concrete_cat_statue wooden_display_shelves_01 brass_diya_lantern wooden_ladder antique_ceramic_vase_01 bronze_shark_statue""".split()
def get(u, p=None):
    if p and os.path.exists(p): return
    r = urllib.request.Request(u, headers={'User-Agent': 'asset-fetch/1.0'})
    for i in range(4):
        try: d = urllib.request.urlopen(r, timeout=60).read(); break
        except Exception as e:
            if i == 3: raise
    if not p: return json.loads(d)
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(d)
def webp(src, dst, size, q=84):
    if os.path.exists(dst): return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im = Image.open(src).convert('RGB'); im.thumbnail((size, size), Image.LANCZOS); im.save(dst, quality=q, method=5)
def tex(n):
    f = get(f'https://api.polyhaven.com/files/{n}')
    for key, s in (('Diffuse', 'diff'), ('nor_gl', 'nor'), ('arm', 'arm')):
        p = f'{C}/tex/{n}_{s}.jpg'; get(f[key]['1k']['jpg']['url'], p); webp(p, f'{A}/tex/{n}_{s}.webp', 1024, 90 if s == 'nor' else 84)
def model(n):
    g = get(f'https://api.polyhaven.com/files/{n}')['gltf']['1k']['gltf']; d = f'{C}/models/{n}'
    get(g['url'], f'{d}/{n}.gltf')
    for rel, x in g['include'].items(): get(x['url'], f'{d}/{rel}')
if __name__ == '__main__':
    only = sys.argv[1:]
    with cf.ThreadPoolExecutor(8) as ex:
        jobs = {ex.submit(tex, n): n for n in TEX} | {ex.submit(model, n): n for n in MODELS}
        for j in cf.as_completed(jobs):
            if j.exception(): print('FEHLER', jobs[j], j.exception())
    # Materialverzeichnis der Modelle
    man = {}
    for n in MODELS:
        d = f'{C}/models/{n}'
        if not os.path.exists(f'{d}/{n}.gltf'): continue
        g = json.load(open(f'{d}/{n}.gltf')); im = [i['uri'] for i in g.get('images', [])]; tx = [t.get('source', t.get('extensions', {}).get('EXT_texture_webp', {}).get('source')) for t in g.get('textures', [])]
        for m in g['materials']:
            p = m.get('pbrMetallicRoughness', {}); e = {}
            for k, t, q in (('diff', p.get('baseColorTexture'), 84), ('arm', p.get('metallicRoughnessTexture'), 80), ('nor', m.get('normalTexture'), 88)):
                if t:
                    u = im[tx[t['index']]]; name = os.path.splitext(os.path.basename(u))[0] + '.webp'; dst = f'{A}/props/{name}'; e[k] = name
                    if not os.path.exists(dst):
                        i = Image.open(f'{d}/{u}'); i = i.convert('RGBA' if m.get('alphaMode', 'OPAQUE') != 'OPAQUE' and k == 'diff' else 'RGB'); i.thumbnail((1024, 1024) if k != 'arm' else (512, 512)); i.save(dst, quality=q, method=5)
            e['alpha'] = m.get('alphaMode', 'OPAQUE'); e['two'] = m.get('doubleSided', False)
            if 'baseColorFactor' in p: e['col'] = p['baseColorFactor']
            for k in ('metallicFactor', 'roughnessFactor'):
                if k in p: e[k] = p[k]
            if 'KHR_materials_transmission' in m.get('extensions', {}): e['glass'] = True
            man[m['name']] = e
    json.dump(man, open(f'{A}/props/materials.json', 'w'), indent=0)
    print(len(man), 'Materialien')
