"""Baukasten für Level 2 bis 5: Pflanzen, Bedienelemente, Rahmen, Podeste."""
from lib import *
from level1 import round_window, wainscot, armchair, paper, sconce, WARM
R = random.Random(27)
def u(a, b): return R.uniform(a, b)
# ---------------------------------------------------------------- Pflanzen
def blade(l, w, bend=60, lift=70, x=0, y=0, z=0, rz=0, mat='leaf', n=7, prof=None, fold=.12, tw=0):
    """Gebogenes Blatt: startet im Punkt, neigt sich nach vorn (+Y lokal); bend = Gesamtkrümmung in Grad, lift = Startwinkel."""
    bm = bmesh.new(); prof = prof or (lambda t: math.sin(pi*min(1, t*.94+.06))**.75); P = Vector((0, 0, 0)); a = lift; rows = []
    for i in range(n+1):
        t = i/n; ww = w*prof(t)*.5; d = Vector((0, math.cos(math.radians(a)), math.sin(math.radians(a)))); up = Vector((0, -d.z, d.y)); tr = math.radians(tw*t); s = Vector((math.cos(tr), 0, 0))+up*math.sin(tr)
        rows.append([bm.verts.new(P-s*ww+up*ww*fold*2), bm.verts.new(P), bm.verts.new(P+s*ww+up*ww*fold*2)]); P = P+d*(l/n); a -= bend/n
    for A, B in zip(rows, rows[1:]):
        for k in (0, 1):
            f = bm.faces.new((A[k], A[k+1], B[k+1], B[k])); f.smooth = True
    with at(x, y, z, rz): commit(bm, mat)
def fern(x, y, z=0, s=1, n=11, mat='leaf'):
    r0 = u(0, 360)
    for k in range(n): blade(u(.5, .8)*s, u(.1, .15)*s, u(80, 130), u(55, 80), x, y, z, r0+360*k/n+u(-12, 12), mat, 5)
def busch(x, y, z=0, s=1, mat='leaf2', n=18, h=.6):
    for k in range(n): a = u(0, 360); q = u(0, .16)*s; blade(u(.3, .6)*s, u(.1, .2)*s, u(20, 90), u(30, 88), x+q*math.cos(a), y+q*math.sin(a), z+u(0, h)*s*.4, a, mat, 4)
def banane(x, y, z=0, s=1, mat='leaf2'):
    lathe([(.09*s, 0), (.075*s, .5*s), (.055*s, 1.1*s), (.02*s, 1.5*s)], x, y, z, 'leaf', 10); r0 = u(0, 360)
    for k in range(8): blade(u(1.1, 1.6)*s, u(.34, .46)*s, u(70, 125), u(62, 84), x, y, z+u(.9, 1.45)*s, r0+k*137.5, mat, 9, lambda t: min(1, t*5)*(1-t**5)**.5*.9+.04, .2)
def palme(x, y, z=0, h=4.5, s=1):
    px, py = u(-.35, .35), u(-.35, .35); pts = [(x+px*(t/6)**2, y+py*(t/6)**2, z+h*t/6) for t in range(7)]
    bm = [(.17*s-.06*s*t/16+(.018 if t % 2 else 0), h*t/16) for t in range(17)]
    tube(pts, .1*s, 'bark', 10); 
    for i in range(14): t = i/14*6; k = int(t); f = t-k; a, b = pts[k], pts[k+1]; ring(.1*s, .016*s, *(a[j]+(b[j]-a[j])*f for j in range(3)), 'bark', 10, 5, 'z')
    top = pts[-1]; del bm
    for k in range(15):
        rz = k*137.5; l = u(1.5, 2.2)*s; lift = u(20, 80); bend = u(70, 120); P = Vector((0, 0, 0)); a = lift; stem = []
        for i in range(9):
            d = Vector((0, math.cos(math.radians(a)), math.sin(math.radians(a)))); stem.append((P.copy(), a)); P = P+d*l/8; a -= bend/8
        with at(*top, rz=rz):
            tube([p for p, _ in stem], .011*s, 'leaf2', 4, False)
            for i, (p, a) in enumerate(stem[1:], 1):
                for q in (0, .5):
                    ll = .5*s*math.sin(pi*min(1, (i+q)/9*.9+.12))
                    for sg in (-1, 1):
                        with at(*p, rx=a): blade(ll, .055*s, 50, -8, 0, q*l/8, 0, -sg*62, 'leaf' if (i+k) % 2 else 'leaf2', 3)
def gras(x, y, z=0, s=1, n=14, mat='leaf2'):
    for k in range(n): a = u(0, 360); q = u(0, .1)*s; blade(u(.25, .55)*s, .018*s, u(30, 100), u(65, 90), x+q*math.cos(a), y+q*math.sin(a), z, a, mat, 4)
def bluete(x, y, z, mat, r=.12, n=9, lift=25, mitte='pet_gelb', bend=30, w=.6, reihen=1):
    for q in range(reihen):
        for k in range(n): blade(r*(1-.22*q), r*w*(1-.15*q), bend, lift+q*24, x, y, z+.004*q, 360*(k+.5*q)/n, mat, 4, fold=.1)
    lathe([(0, .012), (r*.16, .01), (r*.2, 0), (0, -.012)], x, y, z+.006, mitte, 10)
def ranke(pts, dichte=16, s=1, mat='leaf', dick=.012):
    """Kletterpflanze entlang eines Linienzugs."""
    P = [Vector(p) for p in pts]; tube(P, dick, 'bark', 5, False)
    for a, b in zip(P, P[1:]):
        for k in range(max(1, int((b-a).length*dichte))): p = a.lerp(b, u(0, 1)); blade(u(.09, .17)*s, u(.07, .12)*s, u(0, 60), u(-50, 50), *p, u(0, 360), mat if u(0, 1) > .3 else 'leaf2', 3)
def fels(x, y, z, sx, sy, sz, mat='rock', seed=None, sub=3):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); q = [(Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized(), u(.55, .95)) for _ in range(14)]
    for v in bm.verts:
        d = v.co.normalized(); k = 1
        for n, h in q:
            c = d.dot(n)
            if c > h*.98: k = min(k, h/c)
        v.co = Vector((d.x*sx*k, d.y*sy*k, d.z*sz*k))*(1+u(-.015, .015))
    with at(x, y, z): commit(bm, mat, smooth=False)
def topf(x, y, z=0, r=.2, h=.32, mat='rust', erde=True):
    lathe([(0, 0), (r*.7, 0), (r*.92, h*.82), (r*1.05, h*.84), (r*1.05, h), (r*.9, h), (r*.86, h*.86)], x, y, z, mat, 24)
    if erde: cyl(r*.88, .02, x, y, z+h*.84, 'soil', 20)
def beet(pts, h=.34, mat='stone', erde='soil'):
    """Hochbeet mit Steinrand entlang eines Vielecks."""
    n = len(pts); cx = sum(p[0] for p in pts)/n; cy = sum(p[1] for p in pts)/n; ins = [(p[0]+(cx-p[0])*.06, p[1]+(cy-p[1])*.06) for p in pts]
    plate(pts, [ins], h, mat, 'xy', y=h); plate(ins, (), .02, erde, 'xy', y=h*.86)
def bogenbeet(r0, r1, a0, a1, h=.34, n=10):
    P = [(r1*math.sin(math.radians(a0+(a1-a0)*k/n)), r1*math.cos(math.radians(a0+(a1-a0)*k/n))) for k in range(n+1)]+[(r0*math.sin(math.radians(a1-(a1-a0)*k/n)), r0*math.cos(math.radians(a1-(a1-a0)*k/n))) for k in range(n+1)]
    beet(P[::-1], h)
    for k in range(n): a = math.radians(a0+(a1-a0)*(k+.5)/n); rm = (r0+r1)/2; w = 2*r1*math.sin(math.radians(abs(a1-a0)/n/2)); box_col(rm*math.sin(a), rm*math.cos(a), w, r1-r0, h, -math.degrees(a))
def box_col(x, y, w, d, h, rz=0, z=0):
    with at(x, y, z, rz): collider(w, d, h)
# ---------------------------------------------------------------- Bedienelemente (Vorderseite -Y)
def taste(name, x, y, z, r=.032, mat='ivory', zeichen=None, rx=0):
    """Druckknopf in Messingfassung; name z. B. 'g1__set__0_1'."""
    with at(x, y, z, rx=rx):
        ring(r*1.2, r*.2, mat='brass', n=24, m=8)
        with part('bt_'+name):
            lathe([(0, -r*.7), (r*.8, -r*.62), (r, -r*.3), (r, r*.2)], mat=mat, n=24, axis='y')
            if zeichen: pfeil(zeichen, r*.5, -r*.72)
def pfeil(art, s, y):
    """Reliefzeichen: + − < > ^ v o"""
    if art in '+-':
        box(s*1.5, .003, s*.36, 0, y, -s*.18, 'black', 0)
        if art == '+': box(s*.36, .003, s*1.5, 0, y, -s*.75, 'black', 0)
    elif art == 'o': ring(s*.55, s*.16, 0, y, 0, 'black', 20, 6)
    else:
        a = {'^': 0, '>': 90, 'v': 180, '<': 270}[art]
        with at(0, y, 0, ry=a): plate([(-s*.8, -s*.5), (s*.8, -s*.5), (0, s*.8)], (), .003, 'black', 'xz')
def hebel(name, x, y, z, l=.34, mat='red_paint', platte=True, prefix='bt_'):
    """Hebel mit Kugelgriff, schwenkt um die X-Achse."""
    if platte: box(.12, .03, .3, x, y+.015, z-.15, 'brass', .01); box(.028, .012, .2, x, y-.002, z-.1, 'black', .002); bolts([(x+sx*.045, y-.002, z+sz*.13) for sx in (-1, 1) for sz in (-1, 1)], .008)
    with part(prefix+name, x, y, z):
        cyl(.022, .05, -.025, 0, 0, 'brass_dark', 16, 'x'); tube([(0, 0, 0), (0, -l*.75, l*.35)], .011, 'steel', 10); lathe([(0, -.034), (.024, -.026), (.034, 0), (.024, .026), (0, .034)], 0, -l*.8, l*.38, mat, 18)
def rahmen(name, w, h, x=0, y=0, z=0, mat='brass', d=.05, b=.045, rx=0, back='darkwood'):
    """Gerahmte Tafel cv_<name>."""
    with at(x, y, z, rx=rx):
        plate(rect(-w/2-b, -h/2-b, w/2+b, h/2+b), [rect(-w/2, -h/2, w/2, h/2)], d, mat, y=-d*.6); box(w+b*1.4, .02, h+b*1.4, 0, d*.35, -h/2-b*.7, back, .004)
        for sx in (-1, 1):
            for sz in (-1, 1): lathe([(0, -.012), (.012, -.009), (.018, 0)], sx*(w/2+b*.5), -d*.6, sz*(h/2+b*.5), 'brass_dark', 12, 'y')
        canvas(name, w, h, 0, -.004, 0)
def schild(name, w, h, x, y, z, rx=0):
    with at(x, y, z, rx=rx): box(w+.03, .014, h+.03, 0, .008, -h/2-.015, 'brass', .006); canvas(name, w, h, 0, -.003, 0)
def pult(w, d, h, neig=20, mat='mahogany', top='brass_dark'):
    """Pult mit schräger Oberseite; liefert Lage der Schräge über at_pult."""
    t = math.tan(math.radians(neig))*d
    bm = bmesh.new(); v = [bm.verts.new(p) for p in ((-w/2, -d/2, .08), (w/2, -d/2, .08), (w/2, d/2, .08), (-w/2, d/2, .08), (-w/2, -d/2, h), (w/2, -d/2, h), (w/2, d/2, h+t), (-w/2, d/2, h+t))]
    for f in ((0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)): bm.faces.new([v[i] for i in f])
    bmesh.ops.bevel(bm, geom=bm.edges[:], offset=.012, segments=2, profile=.6, affect='EDGES'); commit(bm, mat)
    box(w+.06, d+.06, .1, 0, 0, 0, 'granite', .015); box(w+.02, .02, .05, 0, -d/2-.008, h-.09, 'brass', .006)
    for sx in (-1, 1): box(.05, .03, h-.3, sx*(w/2-.06), -d/2-.01, .12, 'brass', .008); 
    plate(rect(-w/2+.16, .2, w/2-.16, h-.16), [rect(-w/2+.2, .24, w/2-.2, h-.2)], .015, 'brass_dark', y=-d/2-.012)
    collider(w, d, h+t)
@contextmanager
def auf_pult(d, h, neig=20):
    """Bezug auf der Pultschräge: x rechts, z entlang der Schräge nach oben, -Y zeigt zur Person."""
    with at(0, -d/2, h, rx=-(90-neig)): yield
def standfuss(x, y, h, r=.05, mat='brass'):
    lathe([(0, 0), (r*3.4, 0), (r*3.2, .03), (r*1.6, .06), (r, .12), (r*.8, h*.5), (r, h-.05), (r*1.3, h)], x, y, 0, mat, 24)
def laterne(x, y, h=2.6, power=34, col=WARM):
    lathe([(0, 0), (.14, 0), (.13, .08), (.07, .16), (.04, .3), (.032, h*.6), (.04, h-.1), (.07, h)], x, y, 0, 'iron', 16); lathe([(.05, 0), (.13, .03), (.14, .05)], x, y, h, 'brass', 18); lathe([(.15, .36), (.1, .42), (.03, .47), (0, .52)], x, y, h, 'brass', 18)
    for k in range(6): a = k*pi/3; box(.012, .012, .32, x+.125*math.cos(a), y+.125*math.sin(a), h+.05, 'brass', .002, 1)
    with group('VC'): lathe([(0, 0), (.07, .02), (.09, .12), (.07, .22), (0, .27)], x, y, h+.06, 'bulb', 14)
    lamp(x, y, h+.25, power, col, .09, .6); box_col(x, y, .2, .2, h)
def bank(x, y, rz=0): prop('painted_wooden_bench', x, y, 0, rz)
def dokument(name, x, y, z, rz=0, lay=True, w=.21, h=.29): paper(name, w, h, x, y, z, rz, lay)
