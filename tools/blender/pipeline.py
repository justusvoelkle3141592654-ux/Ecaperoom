"""Baut ein Level: Modellieren, zwei Lichtzustände backen, Umgebungen rendern, GLB exportieren.
Aufruf: python levelN.py [--preview ORDNER] [--size 4096] [--samples 48]"""
import sys, os, json, time, subprocess
from lib import *
import lib
def arg(n, d=None): return sys.argv[sys.argv.index(n)+1] if n in sys.argv else d
def outside(A):
    for loc, look, p, col, size in A: add_light('AREA', loc, p, col, size=size, look=look)
def run(name, build, amb=None, env_at=(0, 0, 2.2), previews=None):
    t0 = time.time(); reset(); T = lambda s: print(f'[{time.time()-t0:6.1f}s] {s}', flush=True)
    build(); T('gebaut'); pv = arg('--preview'); size = int(arg('--size', 4096)); samples = int(arg('--samples', 40)); out = os.path.join(ROOT, 'public/assets', name); os.makedirs(out, exist_ok=True); tmp = os.path.join(ROOT, '.cache', name); os.makedirs(tmp, exist_ok=True)
    glass = {k: lib.buckets.pop(k) for k in list(lib.buckets) if k[0] == 'GLASS'}
    objs = finish(); G = []
    for (g, z), bm in glass.items():
        me = bpy.data.meshes.new(f'GLASS_{z}'); used = sorted({f.material_index for f in bm.faces})
        for f in bm.faces: f.material_index = used.index(f.material_index)
        bm.to_mesh(me); bm.free(); [me.materials.append(M(matlist[u])) for u in used]; o = bpy.data.objects.new(f'GLASS_{z}', me); bpy.context.scene.collection.objects.link(o); G.append(o)
    allo = objs['LM']+objs['VC']+objs['PART']
    for o in allo: o.hide_render = o.name.startswith('o5_f')
    print('Flächen', {k: sum(len(o.data.polygons) for o in v) for k, v in objs.items()}, 'Punkte', sum(len(o.data.vertices) for o in allo))
    s = setup_cycles(samples)
    for o in G: o.hide_render = True
    for o in allo:      # durchsichtige und leuchtende Teile werfen keinen Schatten
        if any(m.name in ('glass', 'bulb', 'lamp_teal') for m in o.data.materials) and o.name.startswith('lib_'): o.hide_render = False
    for m in bpy.data.materials:   # Glas wird beim Backen durchlässig
        if m.name == 'glass' or m.name.endswith('_glass') or m.name in ('bulb', 'lamp_teal') or m.name.endswith('bulb') or m.name.endswith('_lamp'):
            nt = m.node_tree; outn = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); mix = nt.nodes.new('ShaderNodeMixShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); lp = nt.nodes.new('ShaderNodeLightPath')
            nt.links.new(lp.outputs['Is Camera Ray'], mix.inputs[0]); nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(b.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], outn.inputs[0])
    A = []; B = []
    def state(k):
        for o in A: o.hide_render = k != 'A'
        for o in B: o.hide_render = k != 'B'
        world((.10, .32, .45), .10) if k == 'A' else world((0, 0, 0), 0)
        for m in bpy.data.materials:
            if m.use_nodes:
                for n in m.node_tree.nodes:
                    if n.type == 'BSDF_PRINCIPLED' and ('bulb' in m.name or m.name.endswith('_lamp') or m.name == 'lamp_teal'): n.inputs['Emission Strength'].default_value = 12 if k == 'B' else 0; n.inputs['Emission Color'].default_value = (1, .75, .45, 1)
    for x in (amb or []): A.append(add_light(*x[0], **x[1]))
    for p, w, c, r in lib.lights: B.append(add_light('POINT', p, w, c, r))
    if pv:
        for st in arg('--states', 'AB'):
            state(st)
            for i, (e, l) in enumerate(previews or []):
                if arg('--only') and str(i) not in arg('--only').split(','): continue
                preview(e, l, os.path.join(pv, f'{name}_{st}{i}.jpg'), samples=14, w=640, h=360)
        T('Vorschau'); return
    json.dump(info, open(f'{out}/info.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    light_uv(objs['LM']); T('Lightmap-UV')
    hidden = [o for o in objs['PART'] if o.name.startswith('lib_')]; vc = objs['VC']+[o for o in objs['PART'] if o not in hidden]; zweit = [o for o in vc if o.name.startswith('o5_f')]; erst = [o for o in vc if o.name.startswith('o5_r')]; haupt = [o for o in vc if o not in zweit]
    if '--nobake' not in sys.argv:
        for k in 'AB':
            state(k); render_env(env_at, f'{ROOT}/tools/blender/env/{name}{k}.hdr', 512, 64); T('env '+k)
            bake_materials(True); s.cycles.samples = samples; bake_lm(objs['LM'], size, f'{tmp}/lm{k}.npy'); T('Lightmap '+k); s.cycles.samples = 64; [setattr(o, 'hide_render', True) for o in zweit]; bake_vc(haupt, k)
            if zweit:       # Austauschstücke stehen am selben Platz und werden getrennt gebacken
                for o in zweit: o.hide_render = False
                for o in erst: o.hide_render = True
                bake_vc(zweit, k)
                for o in erst: o.hide_render = False
            [setattr(o, 'hide_render', True) for o in zweit]; bake_materials(False); T('Punktlicht '+k)
        import subprocess; subprocess.run(['python3', f'{ROOT}/tools/env_mix.py'], check=True)      # Spiegelbilder env0/env1 des Spiels
        merge_vc(vc)
    for o in zweit: o.hide_render = False
    # bewegliche Bibliotheksteile: neutrales Licht
    export(objs['LM']+vc+hidden+G, f'{out}/{name}.glb'); T('exportiert')
    if '--nobake' not in sys.argv: subprocess.run([sys.executable, os.path.join(ROOT, 'tools/blender/encode_lm.py'), name], check=True)
    T('fertig')
