"""ABYSSIA – gemeinsame Modellier-, Back- und Exportfunktionen (Blender als Python-Modul 'bpy')."""
import bpy, bmesh, math, os, json, random
from contextlib import contextmanager
from mathutils import Matrix, Vector
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PH = os.path.join(ROOT, '.cache/ph/models')
pi = math.pi
# Name: (Farbe, Metall, Rauheit, Kachelgröße in m)
MATS = {
 'marble': ((.72,.62,.46),0,.25,2.4), 'granite': ((.10,.09,.085),0,.3,1.5), 'mahogany': ((.20,.055,.02),0,.35,1.6),
 'darkwood': ((.055,.025,.014),0,.35,1.6), 'plaster': ((.55,.52,.42),0,.8,2.5), 'plaster_teal': ((.10,.22,.22),0,.75,2.5),
 'brass': ((.78,.52,.20),1,.3,1.0), 'brass_dark': ((.42,.27,.11),1,.45,1.0), 'copper': ((.72,.33,.18),1,.35,1.0),
 'steel': ((.42,.43,.44),1,.4,1.0), 'iron': ((.09,.09,.095),1,.55,1.0), 'green_paint': ((.035,.10,.065),0,.4,1.2),
 'blue_paint': ((.03,.09,.14),0,.4,1.2), 'red_paint': ((.30,.03,.02),0,.4,1.2), 'leather': ((.12,.055,.03),0,.5,.8), 'velvet': ((.17,.014,.02),0,.9,.6),
 'velvet_teal': ((.02,.16,.17),0,.9,.6),
 'woodfloor': ((.16,.08,.035),0,.5,2.0), 'tiles': ((.45,.37,.28),0,.4,1.6), 'stonefloor': ((.16,.17,.16),0,.6,2.4),
 'stone': ((.25,.22,.18),0,.85,2.2), 'whitetiles': ((.6,.58,.5),0,.3,1.2), 'checker': ((.32,.28,.26),0,.4,2.0), 'rust': ((.25,.12,.06),.3,.7,1.0),
 'porcelain': ((.75,.73,.66),0,.2,1.0), 'black': ((.012,.012,.014),0,.4,1.0), 'paper': ((.72,.62,.42),0,.9,.5), 'rubber': ((.02,.02,.02),0,.8,1.0),
 'glass': ((.8,.9,.9),0,.05,1.0), 'glass_sea': ((.6,.85,.9),0,.02,1.0), 'crystal': ((.3,.8,.85),0,.05,1.0), 'bulb': ((1,.8,.5),0,.4,1.0), 'canvas': ((.7,.6,.42),0,.7,1.0),
 'lamp_teal': ((.3,.9,.9),0,.4,1.0), 'leaf': ((.05,.16,.04),0,.6,.6), 'soil': ((.05,.035,.025),0,.95,.6), 'water': ((.05,.2,.22),0,.02,2.0),
 'floor_hall': ((.5,.42,.32),0,.2,0), 'leaf2': ((.10,.24,.05),0,.6,.6), 'leaf3': ((.025,.10,.055),0,.55,.6), 'bark': ((.13,.085,.05),0,.9,.7), 'moss': ((.055,.11,.03),0,1,2.0),
 'pet_rosa': ((.62,.12,.26),0,.6,1), 'pet_blau': ((.10,.18,.62),0,.6,1), 'pet_orange': ((.75,.24,.03),0,.6,1), 'pet_gelb': ((.78,.58,.06),0,.6,1), 'pet_weiss': ((.75,.75,.70),0,.6,1), 'pet_rot': ((.5,.03,.03),0,.6,1),
 'schirm': ((.70,.68,.60),0,.9,1), 'rock': ((.13,.135,.11),0,.9,2.6), 'gold': ((.9,.62,.22),1,.2,1), 'silver': ((.75,.76,.78),1,.2,1), 'glas_farbe': ((.6,.8,.85),0,.05,1), 'spiegel': ((.8,.85,.85),1,.02,1), 'night': ((.012,.02,.06),0,.5,1), 'ivory': ((.72,.66,.52),0,.35,1), 'plaster_red': ((.24,.05,.04),0,.8,2.5), 'plaster_night': ((.03,.05,.12),0,.8,2.5),
 'slate': ((.10,.11,.12),0,.5,2.4), 'parkett': ((.24,.12,.05),0,.4,1.8), 'damast': ((.20,.02,.03),0,.8,1.4), 'mosaik': ((.42,.40,.34),0,.35,2.0), 'koralle': ((.36,.28,.22),0,.9,2.4), 'mosaikboden': ((.30,.24,.18),0,.35,2.2), 'marmorfliesen': ((.55,.52,.47),0,.25,2.4), 'klippe': ((.18,.17,.15),0,.9,3.0), 'damast_blau': ((.025,.06,.17),0,.8,1.4),
}
EMIT = {'bulb': (1,.75,.45), 'lamp_teal': (.3,.9,1)}
_frame = [Matrix.Identity(4)]
_bucket = ['LM', 'main']      # Gruppe, Zone
_part = [None]
buckets = {}                  # Schlüssel -> bmesh
parts = {}                    # Name -> (bmesh, Matrix)
info = {'colliders': [], 'lamps': [], 'views': [], 'anchors': {}, 'halos': []}
lights = []                   # (Position, Leistung, Farbe, Radius)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def M(name):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True
    if name in MATS:
        c, me, ro, _ = MATS[name]; b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
        b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Metallic'].default_value = me; b.inputs['Roughness'].default_value = ro
        if name in EMIT: b.inputs['Emission Color'].default_value = (*EMIT[name], 1); b.inputs['Emission Strength'].default_value = 0
    elif name.startswith('ph_'):
        e = _phm().get(name[3:], {}); c = e.get('col', [.5, .5, .5, 1])[:3]
        if 'diff' in e:
            from PIL import Image
            c = [(v/255)**2.2 for v in Image.open(os.path.join(ROOT, 'public/assets/props', e['diff'])).convert('RGB').resize((1, 1)).getpixel((0, 0))]
        next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (*c, 1)
    return m
_man = {}
def _phm():
    if not _man: _man.update(json.load(open(os.path.join(ROOT, 'public/assets/props/materials.json'))))
    return _man
@contextmanager
def at(x=0, y=0, z=0, rz=0, rx=0, ry=0, s=1):
    _frame.append(_frame[-1] @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(rz), 4, 'Z') @ Matrix.Rotation(math.radians(rx), 4, 'X') @ Matrix.Rotation(math.radians(ry), 4, 'Y') @ Matrix.Scale(s, 4))
    try: yield
    finally: _frame.pop()
@contextmanager
def group(g=None, zone=None):
    o = list(_bucket); 
    if g: _bucket[0] = g
    if zone: _bucket[1] = zone
    try: yield
    finally: _bucket[:] = o
@contextmanager
def part(name, x=0, y=0, z=0, rz=0, rx=0, ry=0):
    """Eigenständiges, bewegliches Objekt mit Drehpunkt an (x,y,z) im aktuellen Bezugssystem."""
    with at(x, y, z, rz, rx, ry):
        o = _part[0]; bm = bmesh.new(); bm.loops.layers.uv.new('UVMap'); m = _frame[-1].copy(); _part[0] = name; parts[name] = (bm, m)
        _frame.append(Matrix.Identity(4))
        try: yield
        finally: _frame.pop(); _part[0] = o
def target():
    if _part[0]: return parts[_part[0]][0]
    k = tuple(_bucket)
    if k not in buckets: buckets[k] = bmesh.new(); buckets[k].loops.layers.uv.new('UVMap')
    return buckets[k]
matlist = []
def midx(name):
    if name not in matlist: matlist.append(name); M(name)
    return matlist.index(name)
def commit(bm, mat, uv='box', smooth=None):
    """Fügt ein lokales bmesh dem aktuellen Ziel hinzu und vergibt weltmaßstäbliche UVs."""
    fm = _frame[-1]; bm.transform(fm)
    if fm.determinant() < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.normal_update(); layer = bm.loops.layers.uv.get('UVMap') or bm.loops.layers.uv.new('UVMap')
    sc = MATS.get(mat, (0, 0, 0, 1))[3] or 1; i = midx(mat)
    for f in bm.faces:
        f.material_index = i
        if smooth is not None: f.smooth = smooth
        if uv == 'box':
            n = f.normal; a = max(range(3), key=lambda k: abs(n[k]))
            for l in f.loops:
                c = l.vert.co
                l[layer].uv = ((c.y, c.z) if a == 0 else (c.x, c.z) if a == 1 else (c.x, c.y))
                l[layer].uv /= sc
    t = target(); me = bpy.data.meshes.new('tmp'); bm.to_mesh(me); bm.free(); n0 = len(t.faces); t.from_mesh(me); bpy.data.meshes.remove(me)
def box(sx, sy, sz, x=0, y=0, z=0, mat='brass', b=.008, seg=2, base=True, **r):
    """Quader; base=True: z ist die Unterkante."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    b = min(b, sx*.45, sy*.45, sz*.45)
    if b > .0005: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=seg, profile=.6, affect='EDGES')
    if base: bmesh.ops.translate(bm, vec=(0, 0, sz/2), verts=bm.verts)
    with at(x, y, z, **r): commit(bm, mat)
AX = {'z': {}, 'x': {'ry': 90}, 'y': {'rx': -90}}
def lathe(prof, x=0, y=0, z=0, mat='brass', n=24, axis='z', a0=0, a1=360, smooth=True, sharp=35):
    """Drehkörper aus Profil [(r,h),...]; axis gibt die Achse an ('y' zeigt nach hinten)."""
    bm = bmesh.new(); full = abs(a1-a0) >= 359.9; cnt = n if full else n+1; rings = []
    for r, h in prof:
        if r < 1e-5: rings.append([bm.verts.new((0, 0, h))])
        else: rings.append([bm.verts.new((r*math.cos(math.radians(a0+(a1-a0)*k/n)), r*math.sin(math.radians(a0+(a1-a0)*k/n)), h)) for k in range(cnt)])
    for A, B in zip(rings, rings[1:]):
        for k in range(n):
            j = (k+1) % cnt
            if len(A) == 1 and len(B) == 1: continue
            v = [A[0], B[j], B[k]] if len(A) == 1 else [A[k], A[j], B[0]] if len(B) == 1 else [A[k], A[j], B[j], B[k]]
            try: bm.faces.new(v)
            except ValueError: pass
    bm.normal_update()
    for f in bm.faces: f.smooth = smooth
    if smooth:
        es = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(sharp)]
        if es: bmesh.ops.split_edges(bm, edges=es)
    with at(x, y, z, **AX[axis]): commit(bm, mat)
def cyl(r, h, x=0, y=0, z=0, mat='brass', n=20, axis='z', b=.004, r2=None):
    r2 = r if r2 is None else r2; b = min(b, h*.4, r*.4, r2*.4) if min(r, r2) > 0 else 0
    p = [(0, 0), (r-b, 0), (r, b), (r2, h-b), (r2-b, h), (0, h)] if b > 0 else [(0, 0), (r, 0), (r2, h), (0, h)]
    lathe(p, x, y, z, mat, n, axis)
def ring(R, r, x=0, y=0, z=0, mat='brass', n=40, m=10, axis='y', sq=None):
    """Torus; sq=(Breite,Tiefe) ergibt einen Rechteckprofil-Ring."""
    if sq: w, d = sq; b = min(w, d)*.18; p = [(R-w/2, -d/2+b), (R-w/2+b, -d/2), (R+w/2-b, -d/2), (R+w/2, -d/2+b), (R+w/2, d/2-b), (R+w/2-b, d/2), (R-w/2+b, d/2), (R-w/2, d/2-b), (R-w/2, -d/2+b)]
    else: p = [(R+r*math.cos(2*pi*k/m), r*math.sin(2*pi*k/m)) for k in range(m+1)]
    lathe(p, x, y, z, mat, n, axis)
def tube(pts, r, mat='copper', n=10, cap=True, bend=.0):
    """Rohr entlang eines Polygonzugs, Ecken optional abgerundet."""
    P = [Vector(p) for p in pts]
    if bend and len(P) > 2:
        Q = [P[0]]
        for a, b, c in zip(P, P[1:], P[2:]):
            d1 = (a-b).normalized(); d2 = (c-b).normalized(); k = min(bend, (a-b).length*.49, (c-b).length*.49); s, e = b+d1*k, b+d2*k
            for t in range(6): u = t/5; Q.append(s*(1-u)**2+b*2*u*(1-u)+e*u*u)
        P = Q+[P[-1]]
    bm = bmesh.new(); rings = []; up = None
    for i, p in enumerate(P):
        d = ((P[min(i+1, len(P)-1)]-p).normalized()+(p-P[max(i-1, 0)]).normalized()).normalized()
        if up is None: up = d.orthogonal().normalized()
        up = (up-d*up.dot(d)).normalized(); s = d.cross(up)
        rings.append([bm.verts.new(p+(up*math.cos(2*pi*k/n)+s*math.sin(2*pi*k/n))*r) for k in range(n)])
    for A, B in zip(rings, rings[1:]):
        for k in range(n): bm.faces.new((A[k], A[(k+1) % n], B[(k+1) % n], B[k])).smooth = True
    if cap: bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    commit(bm, mat)
def circle(r, n=48, cx=0, cy=0): return [(cx+r*math.cos(2*pi*k/n), cy+r*math.sin(2*pi*k/n)) for k in range(n)]
def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def plate(outer, holes=(), d=.1, mat='brass', plane='xz', b=0, y=0, n_smooth=False):
    """Platte mit Löchern. plane 'xz': steht aufrecht, Vorderseite -Y bei y, Tiefe nach +Y; 'xy': liegt, Oberseite bei z=y."""
    bm = bmesh.new(); E = []
    for loop in [outer, *holes]:
        v = [bm.verts.new((p[0], 0, p[1]) if plane == 'xz' else (p[0], p[1], 0)) for p in loop]
        E += [bm.edges.new((v[i], v[(i+1) % len(v)])) for i in range(len(v))]
    bmesh.ops.triangle_fill(bm, use_beauty=True, use_dissolve=False, edges=E, normal=(0, -1, 0) if plane == 'xz' else (0, 0, 1))
    want = Vector((0, -1, 0)) if plane == 'xz' else Vector((0, 0, 1)); bm.normal_update()
    for f in bm.faces:
        if f.normal.dot(want) < 0: f.normal_flip()
    if d:
        r = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:], use_keep_orig=True); vs = [g for g in r['geom'] if isinstance(g, bmesh.types.BMVert)]
        bmesh.ops.translate(bm, vec=-want*d, verts=vs); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    with at(0, y, 0) if plane == 'xz' else at(0, 0, y): commit(bm, mat)
def quad(w, h, x=0, y=0, z=0, mat='canvas', **r):
    """Aufrechte Fläche mit UV 0..1, Vorderseite -Y, Mittelpunkt (x,y,z)."""
    bm = bmesh.new(); L = bm.loops.layers.uv.new('UVMap'); v = [bm.verts.new(p) for p in ((-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2))]
    f = bm.faces.new(v)
    for l, u in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[L].uv = u
    with at(x, y, z, **r): commit(bm, mat, uv=None)
def canvas(name, w, h, x=0, y=0, z=0, **r):
    with part('cv_'+name, x, y, z, **r): quad(w, h)
def text(s, size, x=0, y=0, z=0, mat='brass', d=.004, align='CENTER'):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.extrude = d; c.align_x = align; c.align_y = 'CENTER'; c.resolution_u = 2
    f = os.path.join(ROOT, '.cache/fonts/Poiret.ttf')
    if os.path.exists(f): c.font = bpy.data.fonts.load(f, check_existing=True)
    o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.objects.remove(o); bpy.data.curves.remove(c); bpy.data.meshes.remove(me)
    with at(x, y, z, rx=90): commit(bm, mat)
def gear(teeth, mat='brass', m=.01, d=.02, hub=.02, spokes=None):
    """Stehendes Zahnrad um die Y-Achse, Mitte im Ursprung."""
    R = teeth*m/2; out = []
    for k in range(teeth):
        a = 2*pi*k/teeth; w = 2*pi/teeth
        for f, r in ((-.27, R-.0062), (-.15, R+.0048), (.15, R+.0048), (.27, R-.0062)): out.append((r*math.sin(a+w*f), r*math.cos(a+w*f)))
    holes = []; sp = spokes if spokes is not None else (0 if R < .07 else 5 if R < .16 else 6)
    if sp:
        ri, ro = hub+.012, R-.024
        for k in range(sp):
            a0, a1 = 2*pi*(k+.14)/sp, 2*pi*(k+.86)/sp
            holes.append([(ro*math.sin(a0+(a1-a0)*t/6), ro*math.cos(a0+(a1-a0)*t/6)) for t in range(7)]+[(ri*math.sin(a1-(a1-a0)*t/3), ri*math.cos(a1-(a1-a0)*t/3)) for t in range(4)])
    plate(out, holes, d, mat, y=-d/2)
    lathe([(.008, -d/2-.008), (hub-.003, -d/2-.008), (hub, -d/2-.005), (hub, d/2+.005), (hub-.003, d/2+.008), (.008, d/2+.008)], mat=mat, axis='y', n=20)
def bolts(pts, r=.012, mat='brass_dark', axis='y'):
    for p in pts: lathe([(0, -r*.7), (r*.6, -r*.6), (r, 0), (r, r*.3)], *p, mat=mat, n=8, axis=axis)
def handwheel(r=.12, mat='red_paint', spokes=5):
    """Handrad um Y-Achse."""
    ring(r, r*.11, mat=mat, n=32, m=8)
    for k in range(spokes): a = 2*pi*k/spokes; tube([(0, 0, 0), (r*math.sin(a), 0, r*math.cos(a))], r*.075, mat, 8, False)
    cyl(r*.24, r*.4, 0, -r*.22, 0, 'brass', axis='y')
def lamp(x, y, z, power=40, col=(1, .68, .36), r=.06, halo=.5):
    p = _frame[-1] @ Vector((x, y, z)); lights.append((p, power, col, r)); info['halos'].append([*gl(p), halo])
def gl(p): return [round(p[0], 4), round(p[2], 4), round(-p[1], 4)]
def collider(sx, sy, sz, x=0, y=0, z=0):
    """Quader-Kollisionskörper (z = Unterkante)."""
    m = _frame[-1]; c = m @ Vector((x, y, z+sz/2)); s = m.to_scale()[0]
    info['colliders'].append([*gl(c), sx*s, sz*s, sy*s, round(m.to_euler().z, 4)])
def anchor(name, x=0, y=0, z=0):
    m = _frame[-1]; info['anchors'][name] = [*gl(m @ Vector((x, y, z))), round(m.to_euler().z, 4)]
def view(id, title, eye, look, floor=None):
    """Blickpunkt für geführte Bewegung und Nahansichten."""
    m = _frame[-1]; info['views'].append({'id': id, 'title': title, 'eye': gl(m @ Vector(eye)), 'look': gl(m @ Vector(look)), **({'floor': floor} if floor is not None else {})})
_ph = {}
def ph(model, faces=4000, only=None, skip=None):
    """Importiert ein Poly-Haven-Modell (reduziert) als Mesh-Datenblock, zentriert, Unterkante z=0."""
    k = (model, only, faces, skip)
    if k in _ph: return _ph[k]
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{PH}/{model}/{model}.gltf'); new = [o for o in bpy.data.objects if o not in before]
    for o in [o for o in new if o.type == 'MESH' and 'cosphere' in (o.name+o.data.name).lower()]: new.remove(o); bpy.data.objects.remove(o, do_unlink=True)
    bpy.context.view_layer.update(); bm = bmesh.new(); mats = []; tot = sum(len(o.data.polygons) for o in new if o.type == 'MESH' and (not only or only in o.name) and not (skip and skip in o.name))
    dg = bpy.context.evaluated_depsgraph_get()
    for o in new:
        if o.type != 'MESH' or (only and only not in o.name) or (skip and skip in o.name): continue
        if tot > faces: md = o.modifiers.new('d', 'DECIMATE'); md.ratio = faces/tot
        bpy.context.view_layer.update(); dg.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world)
        idx = []
        for m in me.materials:
            nm = m.name.split('.')[0]
            idx.append(midx('ph_'+nm))
        t = bmesh.new(); t.from_mesh(me)
        uvs = [l.name for l in t.loops.layers.uv]
        for l in uvs[1:]: t.loops.layers.uv.remove(t.loops.layers.uv[l])
        if uvs and uvs[0] != 'UVMap':
            a = t.loops.layers.uv[uvs[0]]; n = t.loops.layers.uv.new('UVMap'); a = t.loops.layers.uv[uvs[0]]
            for f in t.faces:
                for l in f.loops: l[n].uv = l[a].uv
            t.loops.layers.uv.remove(t.loops.layers.uv[uvs[0]])
        for l in list(t.loops.layers.color)+list(t.loops.layers.float_color): pass
        for f in t.faces: f.material_index = idx[f.material_index] if idx else 0
        t.to_mesh(me); t.free()
        for ca in list(me.color_attributes): me.color_attributes.remove(ca)
        bm.from_mesh(me); bpy.data.meshes.remove(me)
    for o in new:
        if o.name in bpy.data.objects: bpy.data.objects.remove(o, do_unlink=True)
    xs = [v.co for v in bm.verts]; lo = Vector([min(c[i] for c in xs) for i in range(3)]); hi = Vector([max(c[i] for c in xs) for i in range(3)])
    bmesh.ops.translate(bm, verts=bm.verts, vec=(-(lo.x+hi.x)/2, -(lo.y+hi.y)/2, -lo.z))
    me = bpy.data.meshes.new('ph_'+model); bm.to_mesh(me); bm.free(); _ph[k] = (me, hi-lo); print('PH', model, only, [round(c, 2) for c in hi-lo], len(me.polygons), flush=True); return _ph[k]
def prop(model, x=0, y=0, z=0, rz=0, s=1, faces=4000, col=True, only=None, rx=0, ry=0, name=None, skip=None):
    """Setzt ein Modell ein: als statisches Zonenobjekt oder (name) als eigenes, bewegliches Objekt."""
    me, d = ph(model, faces, only, skip)
    if name:
        with part(name, x, y, z, rz, rx, ry):
            _frame[-1] = Matrix.Scale(s, 4); _add(me)
    else:
        with group('VC'), at(x, y, z, rz, rx, ry, s):
            _add(me)
            if col: collider(d.x, d.y, d.z)
    return d
def _add(me):
    t = target(); c = me.copy(); c.transform(_frame[-1]); c.flip_normals() if _frame[-1].determinant() < 0 else None; t.from_mesh(c); bpy.data.meshes.remove(c)

# ---------------------------------------------------------------- Ausgabe
def finish(vc_subdiv=None):
    objs = {'LM': [], 'VC': [], 'PART': []}; col = bpy.context.scene.collection
    def mk(name, bm, m=None):
        me = bpy.data.meshes.new(name); used = sorted({f.material_index for f in bm.faces}); mp = {u: i for i, u in enumerate(used)}
        for f in bm.faces: f.material_index = mp[f.material_index]
        bm.to_mesh(me); bm.free()
        for u in used: me.materials.append(M(matlist[u]))
        o = bpy.data.objects.new(name, me); col.objects.link(o)
        if m: o.matrix_world = m
        return o
    for (g, z), bm in buckets.items(): objs[g].append(mk(f'{g}_{z}', bm))
    for n, (bm, m) in parts.items(): objs['PART'].append(mk(n, bm, m))
    return objs
def sel(os_):
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_: o.select_set(True)
    bpy.context.view_layer.objects.active = os_[0]
def light_uv(objs):
    for o in objs: o.data.uv_layers.new(name='LM'); o.data.uv_layers.active = o.data.uv_layers['LM']
    sel(objs); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0, area_weight=0, correct_aspect=False, scale_to_bounds=False)
    bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale()
    bpy.ops.uv.pack_islands(rotate=True, margin_method='FRACTION', margin=.0012, shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT')
def setup_cycles(samples):
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = samples; c.max_bounces = 6; c.diffuse_bounces = 5; c.glossy_bounces = 2
    c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 6; c.use_adaptive_sampling = False
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; return s
def world(col, strength):
    b = bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value = (*col, 1); b.inputs[1].default_value = strength
def add_light(kind, loc, power, col, r=.1, size=None, look=None):
    l = bpy.data.lights.new('l', kind); l.energy = power; l.color = col
    if kind == 'AREA': l.shape = 'DISK'; l.size = size or 1
    elif kind == 'SPOT': l.spot_size = size or 1; l.shadow_soft_size = r
    else: l.shadow_soft_size = r
    o = bpy.data.objects.new('l', l); bpy.context.scene.collection.objects.link(o); o.location = loc
    if look is not None: o.rotation_euler = (Vector(look)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    o.visible_camera = False; return o
def bake_materials(on):
    """Zum Backen zählt nur die Bestrahlungsstärke: Metalle gelten vorübergehend als diffus."""
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        b = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if b and not b.inputs['Metallic'].is_linked: b.inputs['Metallic'].default_value = 0 if on else MATS.get(m.name, (0, 0, 0))[1]
def bake_lm(objs, size, path):
    im = bpy.data.images.new('lm', size, size, float_buffer=True, alpha=True); im.generated_color = (0, 0, 0, 0)
    ns = []
    for o in objs:
        for s in o.material_slots:
            nt = s.material.node_tree
            if any(n[0] == nt for n in ns): continue
            t = nt.nodes.new('ShaderNodeTexImage'); t.image = im; nt.nodes.active = t; ns.append((nt, t))
    sel(objs); b = bpy.context.scene.render.bake; b.use_pass_direct = b.use_pass_indirect = True; b.use_pass_color = False; b.margin = 6; b.use_clear = False; b.target = 'IMAGE_TEXTURES'
    bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, margin=6, use_clear=False)
    import numpy as np
    a = np.empty(size*size*4, np.float32); im.pixels.foreach_get(a); a = a.reshape(size, size, 4)[..., :3]; np.save(path, a.astype(np.float16))
    for nt, t in ns: nt.nodes.remove(t)
    bpy.data.images.remove(im)
def bake_vc(objs, attr):
    for o in objs:
        me = o.data
        if attr not in me.color_attributes: me.color_attributes.new(attr, 'FLOAT_COLOR', 'POINT')
        me.color_attributes.active_color = me.color_attributes[attr]
    b = bpy.context.scene.render.bake; b.target = 'VERTEX_COLORS'; b.use_pass_color = False
    sel(objs); bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, target='VERTEX_COLORS')
def merge_vc(objs, scale=.25):
    """Fasst Zustand A (Helligkeit -> Alpha) und Zustand B (RGB) in COLOR_0 zusammen, wurzelkodiert."""
    import numpy as np
    for o in objs:
        me = o.data; n = len(me.vertices); A = np.zeros(n*4, np.float32); B = np.zeros(n*4, np.float32)
        me.color_attributes['A'].data.foreach_get('color', A); me.color_attributes['B'].data.foreach_get('color', B); A = A.reshape(-1, 4); B = B.reshape(-1, 4)
        out = np.concatenate([np.sqrt(np.clip(B[:, :3]*scale, 0, 1)), np.sqrt(np.clip((A[:, :3]@[.25, .5, .25])*scale, 0, 1))[:, None]], 1).astype(np.float32)
        for k in ('A', 'B'): me.color_attributes.remove(me.color_attributes[k])
        c = me.color_attributes.new('Color', 'FLOAT_COLOR', 'POINT'); c.data.foreach_set('color', out.ravel()); me.color_attributes.active_color = c; me.color_attributes.render_color_index = 0
def render_env(loc, path, w=512, samples=96):
    s = bpy.context.scene; cam = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', cam); s.collection.objects.link(o); o.location = loc; o.rotation_euler = (pi/2, 0, 0)
    cam.type = 'PANO'
    try: cam.panorama_type = 'EQUIRECTANGULAR'
    except Exception: cam.cycles.panorama_type = 'EQUIRECTANGULAR'
    s.camera = o; s.render.resolution_x = w; s.render.resolution_y = w//2; s.cycles.samples = samples; s.cycles.use_denoising = True
    s.render.image_settings.file_format = 'HDR'; s.render.filepath = path; s.render.image_settings.color_mode = 'RGB'; s.view_settings.view_transform = 'Raw' if 'Raw' in [i.name for i in bpy.types.ColorManagedViewSettings.bl_rna.properties['view_transform'].enum_items] else 'Standard'; bpy.ops.render.render(write_still=True)
def preview(eye, look, path, w=960, h=540, samples=48, lens=20):
    s = bpy.context.scene; cam = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', cam); s.collection.objects.link(o); o.location = eye; o.rotation_euler = (Vector(look)-Vector(eye)).to_track_quat('-Z', 'Y').to_euler(); cam.lens = lens
    s.camera = o; s.render.resolution_x = w; s.render.resolution_y = h; s.cycles.samples = samples; s.cycles.use_denoising = True; s.view_settings.view_transform = 'AgX'; s.render.image_settings.file_format = 'JPEG'; s.render.filepath = path; bpy.ops.render.render(write_still=True)
def export(objs, path, vc=True):
    sel(objs)
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True, export_materials='EXPORT', export_image_format='NONE', export_yup=True, export_apply=False, export_animations=False,
        export_vertex_color='ACTIVE' if vc else 'NONE', export_all_vertex_colors=False, export_active_vertex_color_when_no_material=True, export_texcoords=True, export_normals=True, export_tangents=False, export_draco_mesh_compression_enable=False)
