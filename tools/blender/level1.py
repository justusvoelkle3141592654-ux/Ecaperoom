"""Level 1 – Die vergessene Empfangshalle: Geometrie, Einrichtung, Licht."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
random.seed(1927)
W, L, H = 8, 15, 7.5      # halbe Breite, halbe Länge, Wandhöhe
PIL_W = [-9.6, -6.2, -1.7, 3.8, 8.2, 11.2]
SR = [('west_s', -8.5, .5), ('west_n', 1.5, 10.5), ('east_s', -8.5, .5), ('east_n', 1.5, 10.5)]
WARM = (1, .66, .34)

def round_window(r, bars=8, small=False):
    """Rundfenster im lokalen Bezug (Öffnung bei y=0, Raum in -Y)."""
    n = 64 if r > 1.5 else 40
    ring(r+.09, 0, mat='brass', n=n, sq=(.26, .16)); ring(r-.02, .03, 0, -.05, 0, 'brass_dark', n, 8); ring(r+.24, .022, 0, -.02, 0, 'copper', n, 8)
    bolts([((r+.13)*math.cos(2*pi*k/(bars*3)), -.085, (r+.13)*math.sin(2*pi*k/(bars*3))) for k in range(bars*3)], .02)
    ring(r+.05, 0, 0, .3, 0, 'iron', n, sq=(.12, .5))
    if r > 1.5:
        ring(r*.42, 0, 0, .06, 0, 'brass_dark', n, sq=(.05, .08))
        for k in range(bars):
            a = 2*pi*(k+.5)/bars
            with at(0, .06, 0, ry=math.degrees(a)): box(.05, .08, r*.58, 0, 0, r*.42, 'brass_dark', .006, 1)
            if r > 3:
                a2 = 2*pi*k/bars; ring(r*.13, 0, r*.71*math.sin(a2), .06, r*.71*math.cos(a2), 'brass_dark', 28, sq=(.04, .07))
        if r > 3: ring(r*.12, 0, 0, .06, 0, 'brass', 28, sq=(.06, .1))
    else:
        for a in (0, 90): 
            with at(0, .06, 0, ry=a): box(.035, .05, 2*r, 0, 0, -r, 'brass_dark', .005, 1)
    with group('GLASS'), at(0, .1, 0): lathe([(0, 0), (r+.02, 0)], mat='glass_sea', axis='y', n=n)

def wainscot(x0, x1, h=2.5):
    """Mahagoni-Täfelung entlang lokaler X-Achse, Wandfläche bei y=0, Raum in -Y."""
    w = x1-x0
    if w < .3: return
    box(w, .06, h, (x0+x1)/2, -.03, 0, 'mahogany', .004, 1); box(w, .12, .22, (x0+x1)/2, -.06, 0, 'granite', .01); box(w, .13, .07, (x0+x1)/2, -.065, h, 'mahogany', .02, 3); box(w, .09, .035, (x0+x1)/2, -.05, h-.1, 'brass', .006)
    n = max(1, round(w/.85)); pw = w/n
    for k in range(n):
        cx = x0+pw*(k+.5)
        for z0, ph_ in (((.34, 1.25), (1.72, .55)) if h > 2 else ((.34, h-.5),)):
            iw, ih = pw-.2, ph_
            plate(rect(cx-iw/2, z0, cx+iw/2, z0+ih), [rect(cx-iw/2+.035, z0+.035, cx+iw/2-.035, z0+ih-.035)], .03, 'mahogany', y=-.09)
            box(iw-.16, .025, ih-.16, cx, -.07, z0+.08, 'mahogany', .012, 2)

def sconce(z=2.95):
    """Jugendstil-Wandleuchte, Wand bei y=0."""
    lathe([(0, -.03), (.07, -.03), (.09, 0)], 0, 0, z, 'brass', 20, 'y'); tube([(0, 0, z), (0, -.14, z-.03), (0, -.2, z+.05)], .012, 'brass', 8, bend=.06)
    lathe([(.02, 0), (.05, .02), (.055, .05)], 0, -.2, z+.04, 'brass', 16); 
    with group('VC'): lathe([(.045, 0), (.075, .05), (.085, .12), (.06, .19), (.02, .215), (0, .218)], 0, -.2, z+.08, 'bulb', 16)
    lamp(0, -.24, z+.2, 26, WARM, .07, .55)

def pilaster(rz):
    """Wandpfeiler mit Marmorschaft; lokal Wand bei y=0."""
    box(.62, .34, .5, 0, -.17, 0, 'granite', .02); box(.54, .3, .06, 0, -.15, .5, 'brass', .01)
    box(.46, .24, 5.9, 0, -.12, .56, 'marble', .015)
    for dx in (-.15, 0, .15): box(.035, .02, 5.2, dx, -.245, .9, 'brass', .006, 1)
    for k, (w, d) in enumerate(((.52, .28), (.58, .32), (.66, .38))): box(w, d, .1, 0, -d/2, 6.46+k*.1, 'brass' if k == 1 else 'marble', .02)
    for k in range(5): box(.04, .03, .5-abs(k-2)*.12, (k-2)*.08, -.255, 5.75, 'brass', .006, 1)

def side_wall(sgn, y0, y1):
    """Seitenwand der Halle mit Türen und Rundfenstern. sgn=-1 West, +1 Ost."""
    with at(sgn*W, 0, 0, rz=-90*sgn):
        s = sgn    # lokal x = -s * Welt-y ... Ost (rz=-90): x_lokal=(-y); West (rz=90): x_lokal=y
        X = lambda y: -s*y
        doors = [-4, 6]; lows = [-12.1, 13.1]; ups = [-12.1, -7.9, -4, 6, 9.7, 13.1] if sgn > 0 else [-12.1, -7.9, -4, 6, 9.7, 13.1]
        holes = []
        for d in doors:
            a = X(d); holes.append([(a+.95, 0.001), (a+.95, 2.2)]+[(a+.95*math.cos(t*pi/12), 2.2+.75*math.sin(t*pi/12)) for t in range(1, 12)]+[(a-.95, 2.2), (a-.95, .001)])
        for w in lows: holes.append(circle(1.75, 64, X(w), 2.35))
        for u in ups: holes.append(circle(1.05 if abs(u) < 12 else .8, 40, X(u), 5.75))
        out = rect(-L-.3, -.02, L+.3, H)
        plate(out, holes, .5, 'plaster', y=0)
        for w in lows:
            with at(X(w), 0, 2.35): round_window(1.75, 10)
        for u in ups:
            with at(X(u), 0, 5.75): round_window(1.05 if abs(u) < 12 else .8, 6)
        # Täfelung zwischen den Öffnungen
        edges = sorted([(-L, None), (L, None)]+[(X(d)-1.2, X(d)+1.2) for d in doors]+[(X(w)-2.15, X(w)+2.15) for w in lows], key=lambda e: e[0]); cur = -L
        for e in edges:
            if e[1] is None: continue
            wainscot(cur, e[0]); cur = e[1]
        wainscot(cur, L)
        for w in lows: box(4.3, .1, .4, X(w), -.05, 0, 'granite', .01); wainscot_low(X(w))
        box(2*L, .16, .12, 0, -.08, 4.35, 'marble', .02); box(2*L, .1, .04, 0, -.05, 4.27, 'brass', .008); box(2*L, .3, .22, 0, -.15, H-.24, 'marble', .03); box(2*L, .2, .06, 0, -.1, H-.32, 'brass', .01)
        for y in PIL_W:
            if abs(y+1.7) < .1 and sgn < 0: pass
            with at(X(y), 0, 0): pilaster(0)
        for d in doors:
            with at(X(d), 0, 0): portal()
        for y in (-10.0+.0, -6.2, -1.7, 3.8, 8.2, 11.2):
            pass
        for y in (-6.95, -1.05, 3.15, 8.95): 
            with at(X(y), -.07, 0): sconce(2.95)
def wainscot_low(x): pass
def portal():
    """Türrahmen mit Bogen und Messingprofil, Wand bei y=0."""
    for sx in (-1, 1): box(.2, .2, 2.25, sx*1.05, -.06, 0, 'darkwood', .02); box(.05, .05, 2.2, sx*1.05, -.18, .05, 'brass', .008, 1)
    n = 24
    for r, w, d, m, y in ((1.05, .2, .2, 'darkwood', -.06), (1.05, .05, .05, 'brass', -.18)):
        prof = [(r-w/2, y-d/2), (r+w/2, y-d/2), (r+w/2, y+d/2), (r-w/2, y+d/2), (r-w/2, y-d/2)]
        with at(0, 0, 2.2, s=1):
            lathe([(a, -b) for a, b in prof][::-1], mat=m, axis='y', n=n, a0=180, a1=360, sharp=30)
    lathe([(0, -.06), (.1, -.05), (.14, 0)], 0, -.18, 3.28, 'brass', 24, 'y')
    box(1.9, .5, .02, 0, .25, 0, 'granite', .003, 1)

def door(name, sign):
    """Zweiflügelige Tür in einem Portal; Flügel sind bewegliche Teile."""
    for sx, sfx in ((-1, 'l'), (1, 'r')):
        with part(f'door_{name}_{sfx}', sx*.94, .1, .02):
            def X(a): return -sx*a
            top = [(X(.0), 2.18)]+[(X(.94-.94*math.cos(t*pi/16)), 2.18+.7*math.sin(t*pi/16)) for t in range(1, 9)]
            out = [(X(0), 0), (X(.935), 0)]+top[::-1]
            if sx > 0: out = out[::-1]
            hole = [(X(.2), 1.35), (X(.76), 1.35), (X(.76), 2.1), (X(.2), 2.1)]
            plate(out, [hole], .055, 'mahogany', y=-.027)
            box(.62, .075, .85, X(.48), 0, .28, 'mahogany', .02); box(.6, .012, .82, X(.48), 0, 1.31, 'glass', 0)
            for z in (.18, 1.2): box(.72, .07, .03, X(.48), 0, z, 'brass', .006, 1)
            for z in (1.52, 1.72, 1.92): box(.56, .02, .012, X(.48), 0, z, 'brass', 0)
            cyl(.02, .05, X(.86), -.06, 1.05, 'brass', 12, 'y'); lathe([(0, -.05), (.025, -.045), (.034, -.02), (.02, 0)], X(.86), -.06, 1.05, 'brass', 16, 'y'); box(.05, .07, .3, X(.86), 0, .92, 'brass', .006)
            box(.9, .062, .16, X(.47), 0, .02, 'brass_dark', .004, 1)

def hall():
    # Boden mit runder Luke
    with group('LM', 'hall'):
        plate(rect(-W, -L, W, L), [circle(1.85, 72, 0, 7)], .3, 'floor_hall', 'xy', y=0)
        ring(1.92, 0, 0, 7, .005, 'brass', 72, axis='z', sq=(.16, .05)); 
        side_wall(-1, 0, 0); side_wall(1, 0, 0)
        # Nordwand: Rosenfenster
        with at(0, L, 0):
            arch = [(-W-.5, -.02), (W+.5, -.02), (W+.5, H)]+[(W*math.cos(t*pi/40), H+3.4*math.sin(t*pi/40)) for t in range(1, 40)]+[(-W-.5, H)]
            plate(arch, [circle(3.3, 96, 0, 4.7), circle(.7, 32, -5.6, 5.4), circle(.7, 32, 5.6, 5.4)], .5, 'plaster', y=0)
            with at(0, 0, 4.7): round_window(3.3, 12)
            for x in (-5.6, 5.6):
                with at(x, 0, 5.4): round_window(.7, 5)
            wainscot(-W, W, 1.05); box(2*W, .3, .22, 0, -.15, H-.24, 'marble', .03)
            for x in (-6.9, -4.1, 4.1, 6.9):
                with at(x, 0, 0): pilaster(0)
        # Südwand: Schleuse
        with at(0, -L, 0, rz=180):
            arch = [(-W-.5, -.02), (W+.5, -.02), (W+.5, H)]+[(W*math.cos(t*pi/40), H+3.4*math.sin(t*pi/40)) for t in range(1, 40)]+[(-W-.5, H)]
            plate(arch, [circle(1.45, 64, 0, 1.4)[0:64]], .5, 'plaster', y=0)
            wainscot(-W, -1.9); wainscot(1.9, W); box(2*W, .3, .22, 0, -.15, H-.24, 'marble', .03); box(2*W, .16, .12, 0, -.08, 4.35, 'marble', .02)
            for x in (-6.9, -3.2, 3.2, 6.9):
                with at(x, 0, 0): pilaster(0)
            airlock()
            text('ABYSSIA', .95, 0, -.06, 5.55, 'brass', .03); text('WILLKOMMEN IN DER TIEFE', .3, 0, -.05, 4.8, 'brass', .015)
            for x in (-2.6, 2.6): box(1.0, .03, .03, x, -.03, 4.8, 'brass', .005, 1)
            for x in (-5, 5):
                with at(x, -.07, 0): sconce(2.95)
        # Gewölbe: Rippen und Glas
        for k in range(11):
            y = -L+k*3.0; w = .34 if k % 2 == 0 else .16
            pts = [(W*math.cos(t*pi/32), H+3.4*math.sin(t*pi/32)) for t in range(33)]; inn = [((W-.22)*math.cos(t*pi/32), H+3.18*math.sin(t*pi/32)) for t in range(33)]
            plate(pts+inn[::-1], [], w, 'brass_dark' if k % 2 else 'brass', y=y-w/2)
        for t in range(1, 16):
            a = t*pi/16; c, s = math.cos(a), math.sin(a); tube([((W-.08)*c, -L, H+3.32*s), ((W-.08)*c, L, H+3.32*s)], .045 if t != 8 else .1, 'brass_dark', 6, False)
        with group('GLASS'):
            bm = bmesh.new(); prev = None
            for t in range(33):
                a = t*pi/32; v = [bm.verts.new((W*math.cos(a), y, H+3.4*math.sin(a))) for y in (-L, L)]
                if prev: bm.faces.new((prev[0], prev[1], v[1], v[0])).smooth = True
                prev = v
            commit(bm, 'glass_sea')
    # Lukensegmente (Iris aus 8 Sektoren)
    for k in range(8):
        with at(0, 7, 0, rz=k*45), part(f'hatch_{k}', 0, 0, 0):
            a0, a1 = math.radians(.35), math.radians(44.65); arc = [(1.83*math.cos(a0+(a1-a0)*t/9), 1.83*math.sin(a0+(a1-a0)*t/9)) for t in range(10)]
            plate([(.02, .008)]+arc, [], .06, 'granite' if k % 2 else 'marble', 'xy', y=.0)
            m = math.radians(22.5); plate([(.55*math.cos(m-.18), .55*math.sin(m-.18)), (1.62*math.cos(m), 1.62*math.sin(m)), (.55*math.cos(m+.18), .55*math.sin(m+.18)), (.3*math.cos(m), .3*math.sin(m))], [], .02, 'brass', 'xy', y=.004)

def airlock():
    """Schleusenkammer hinter der Südwand (lokal: Raum in -Y, Kammer in +Y)."""
    ring(1.55, 0, 0, -.02, 1.4, 'brass', 64, sq=(.3, .22)); bolts([(1.6*math.cos(2*pi*k/24), -.14, 1.4+1.6*math.sin(2*pi*k/24)) for k in range(24)], .035); ring(1.38, 0, 0, .25, 1.4, 'iron', 64, sq=(.14, .5))
    with at(0, .5, 1.4): lathe([(1.45, 0), (1.45, 4)][::-1], mat='steel', axis='y', n=48)
    for k in range(5): ring(1.4, .05, 0, .8+k*.8, 1.4, 'brass_dark', 48, 8)
    box(2.2, 4.4, .12, 0, 2.3, 0, 'iron', .01); box(.9, 4.2, .02, 0, 2.3, .12, 'rubber', .004)
    lathe([(0, 0), (1.45, 0)], 0, 4.5, 1.4, 'steel', 48, 'y'); ring(.75, 0, 0, 4.42, 1.4, 'brass', 40, sq=(.16, .14)); bolts([(.76*math.cos(2*pi*k/12), 4.33, 1.4+.76*math.sin(2*pi*k/12)) for k in range(12)], .03)
    with at(0, 4.4, 1.4): handwheel(.32, 'brass', 6)
    for sx in (-1, 1): tube([(sx*1.2, .5, 2.05), (sx*1.2, 4.4, 2.05)], .035, 'copper'); tube([(sx*1.28, .5, .75), (sx*1.28, 4.4, .75)], .05, 'copper')
    lamp(0, 2.2, 2.55, 30, (.55, .85, 1), .15, .5)
    with group('VC'): lathe([(0, -.05), (.12, -.04), (.14, 0)], 0, 2.2, 2.72, 'lamp_teal', 20)
    # runde Schleusentür als bewegliches Teil
    with part('airlock_door', 0, .28, 1.4):
        lathe([(0, -.1), (.5, -.1), (.55, -.06), (1.2, -.05), (1.3, 0), (1.3, .08), (0, .08)][::1], mat='steel', axis='y', n=56)
        ring(1.05, .04, 0, -.06, 0, 'brass', 48, 8); ring(.52, .03, 0, -.1, 0, 'brass', 40, 8)
        for k in range(8): a = pi*k/4; tube([(.6*math.cos(a), -.08, .6*math.sin(a)), (1.18*math.cos(a), -.08, 1.18*math.sin(a))], .035, 'brass_dark', 8)
        with at(0, -.17, 0): handwheel(.36, 'brass', 6)

def ticket_machine():
    collider(1.5, .75, 2.4, 0, -.38, 0)
    with group('LM'):
        box(1.5, .7, .16, 0, -.36, 0, 'granite', .015); box(1.4, .62, 2.05, 0, -.33, .16, 'mahogany', .025, 3); box(1.5, .7, .1, 0, -.36, 2.2, 'mahogany', .03, 3)
        pts = [(-.7, 2.3), (.7, 2.3)]+[(.7*math.cos(t*pi/16), 2.3+.34*math.sin(t*pi/16)) for t in range(1, 16)]; plate(pts, [], .12, 'mahogany', y=-.42)
    with group('VC'):
        box(1.16, .03, 1.5, 0, -.65, .62, 'brass', .012); bolts([(sx*.54, -.67, z) for sx in (-1, 1) for z in (.68, 1.1, 1.55, 2.05)], .013)
        ring(.6, .018, 0, -.44, 2.3, 'brass', 40, 8); lathe([(0, -.03), (.1, -.02), (.12, 0)], 0, -.43, 2.46, 'brass', 20, 'y')
        box(.86, .02, .3, 0, -.662, 1.72, 'brass_dark', .01); box(.86, .02, .19, 0, -.662, 1.43, 'brass_dark', .01)
        box(.5, .03, .56, -.27, -.662, .72, 'black', .01); box(.36, .08, .05, .32, -.66, .7, 'brass_dark', .01); box(.3, .1, .015, .32, -.665, .745, 'black', .002)
        for sx in (-1, 1): lathe([(0, 0), (.055, .0), (.075, .1), (.05, .2), (0, .22)], sx*.62, -.72, 2.32, 'bulb', 14)
    lamp(-.62, -.8, 2.5, 8, WARM, .05, .4); lamp(.62, -.8, 2.5, 8, WARM, .05, .4)
    canvas('tm_dest', .8, .24, 0, -.675, 1.87); canvas('tm_time', .8, .14, 0, -.675, 1.525); canvas('tm_title', 1.0, .2, 0, -.4255, 2.42-.02+.0)
    for n, x, z in (('dest_prev', -.5, 1.87), ('dest_next', .5, 1.87), ('time_prev', -.5, 1.525), ('time_next', .5, 1.525)):
        with part('tm_'+n, x, -.67, z): cyl(.036, .035, 0, -.035, 0, 'brass_dark', 18, 'y'); cyl(.027, .012, 0, -.045, 0, 'porcelain', 18, 'y')
    for r in range(4):
        for c in range(3):
            with part(f'tm_p{r}{c}', -.41+c*.14, -.685, 1.2-r*.125): cyl(.036, .02, 0, -.02, 0, 'brass', 16, 'y')
    with part('tm_lever', .32, -.67, 1.12): cyl(.05, .05, 0, -.05, 0, 'brass_dark', 20, 'y'); tube([(0, -.05, 0), (0, -.1, 0), (0, -.14, .2)], .014, 'steel', 8, bend=.03); lathe([(0, -.03), (.03, -.015), (.03, .015), (0, .03)], 0, -.14, .22, 'red_paint', 14)
    anchor('tm_ticket', .32, -.75, .76); view('p1', 'Fahrkartenautomat', (0, -2.0, 1.55), (0, -.6, 1.35))

def clocks():
    """Vier Stationsuhren an der Ostwand; Wandfläche bei y=0."""
    with group('LM'): box(5.1, .1, 1.75, 0, -.08, 1.55, 'darkwood', .03, 3)
    names = 4
    for k in range(names):
        x = -1.86+k*1.24
        with at(x, -.14, 2.55), group('VC'):
            lathe([(.44, .02), (.49, -.03), (.5, -.08), (.46, -.12), (.42, -.09), (.41, -.03), (0, -.03)][::-1], mat='brass', axis='y', n=48)
            box(.78, .03, .16, 0, 0, -.72, 'brass_dark', .01); bolts([(sx*.35, -.02, -.64) for sx in (-1, 1)], .01)
            canvas(f'clock{k}', .82, .82, 0, -.036, 0); canvas(f'clockname{k}', .66, .12, 0, -.018, -.64)
            with part(f'clk{k}_h', 0, -.055, 0): plate([(-.012, -.05), (.012, -.05), (.024, .14), (0, .25), (-.024, .14)], [], .006, 'black')
            with part(f'clk{k}_m', 0, -.07, 0): plate([(-.008, -.07), (.008, -.07), (.015, .2), (0, .365), (-.015, .2)], [], .005, 'black'); cyl(.022, .02, 0, -.018, 0, 'brass', 16, 'y')
            for n, dx in (('minus', -.2), ('plus', .2)):
                with part(f'clk{k}_{n}', dx, -.02, -.84):
                    cyl(.055, .05, 0, -.05, 0, 'brass', 20, 'y'); s = 1 if dx > 0 else -1; plate([(-.02*s, -.026), (.03*s, 0), (-.02*s, .026)][::s], [], .006, 'black', y=-.056)
    view('p2', 'Stationsuhren', (0, -3.3, 1.75), (0, 0, 2.15)); 
    with at(0, -.12, 1.45): canvas('clockplate', 1.5, .16)

def lockers():
    collider(5.2, .65, 2.6, 0, -.32, 0)
    with group('LM'): box(5.2, .6, .14, 0, -.3, 0, 'granite', .01); box(5.2, .55, 2.36, 0, -.28, .14, 'green_paint', .01); box(5.3, .66, .1, 0, -.33, 2.5, 'mahogany', .02)
    n = 0
    for r in range(4):
        for c in range(8):
            n += 1; x, z = -2.27+c*.649, 1.94-r*.585+.0
            if n == 13: continue
            with at(x, -.555, z), group('VC'):
                box(.6, .025, .53, 0, 0, -.265+.0, 'green_paint', .008); plate(rect(-.27, -.235, .27, .235), [rect(-.25, -.215, .25, .215)], .012, 'brass_dark', y=-.024)
                for k in range(3): box(.2, .012, .01, 0, -.018, .14-k*.03, 'black', 0)
                box(.12, .01, .055, 0, -.018, -.06+.0, 'brass', .004, 1); text(str(n), .045, 0, -.026, -.033, 'black', .001)
                cyl(.022, .03, .2, -.045, -.05, 'brass', 14, 'y')
            if r in (1, 2) and c in (1, 6): pass
    x, z = -2.27+4*.649, 1.94-.585
    with at(x, -.555, z):
        with group('VC'):
            plate(rect(-.3, -.265, .3, .265), [rect(-.27, -.235, .27, .235)], .04, 'brass', y=-.04)
            box(.54, .02, .47, 0, .03, -.235, 'velvet_teal', .002, 1)
        with part('lk_door', -.27, -.035, 0):
            box(.54, .03, .47, .27, 0, -.235, 'brass_dark', .008); plate(rect(.03, -.215, .51, .215), [rect(.05, -.195, .49, .195)], .008, 'brass', y=-.022); text('13', .055, .27, -.018, .16, 'black', .002)
            box(.42, .012, .13, .27, -.018, -.045-.02, 'black', .004, 1)
        for k in range(5):
            with at(-.17+k*.085, -.0, 0):
                canvas(f'lk{k}', .076, .1, 0, -.062, 0)
                for nme, dz in (('up', .085), ('dn', -.085)):
                    with part(f'lk{k}_{nme}', 0, -.052, dz): plate([(-.025, -.012), (.025, -.012), (0, .02)] if dz > 0 else [(-.025, .012), (0, -.02), (.025, .012)], [], .012, 'brass', y=-.012)
        with part('lk_handle', .19, -.055, -.16): cyl(.03, .02, 0, -.02, 0, 'brass', 18, 'y'); box(.02, .02, .09, 0, -.03, -.01, 'brass', .005)
        anchor('lk_inside', 0, -.02, -.1)
        view('p4', 'Schließfach 13', (0, -1.05, .12), (0, 0, 0))

def pipe_panel():
    """Rohrpostschalttafel: Raster 7x4, Fliese .34 m."""
    collider(4.4, .5, 2.6, 0, -.22, 0)
    with group('LM'): box(4.4, .16, 2.55, 0, -.08, .05, 'darkwood', .02); box(4.4, .5, .55, 0, -.25, 0, 'mahogany', .02, 3); box(4.5, .56, .05, 0, -.27, .55, 'marble', .012)
    with group('VC'):
        box(2.5, .03, 1.48, 0, -.17, .82, 'blue_paint', .01); plate(rect(-1.3, .77, 1.3, 2.35), [rect(-1.22, .85, 1.22, 2.27)], .05, 'brass', y=-.215); bolts([(sx*1.26, -.225, z) for sx in (-1, 1) for z in (.82, 1.3, 1.8, 2.3)], .014)
        for r in range(4):
            z = .85+.0+(3-r)*.34+.2; tube([(1.2, -.22, z), (1.62, -.22, z), (1.62, -.22, z), (1.95, -.14, z)], .055, 'brass', 12); cyl(.075, .06, 1.24, -.22, z, 'brass_dark', 18, 'x')
        z0 = .85+.2+.34*2; tube([(-1.2, -.22, z0), (-1.75, -.22, z0), (-1.75, -.22, 2.9), (-1.75, -.1, 3.6)], .06, 'brass', 14, bend=.18); cyl(.08, .06, -1.3, -.22, z0, 'brass_dark', 18, 'x')
        lathe([(.075, 0), (.09, .02), (.09, .3), (.075, .32)], -1.75, -.22, 1.05, 'glass', 16); cyl(.1, .06, -1.75, -.22, .99, 'brass', 20); cyl(.1, .05, -1.75, -.22, 1.37, 'brass', 20)
    for r in range(4): canvas(f'po_dst{r}', .42, .16, 1.62+.12, -.2-.09, .85+(3-r)*.34+.2-.0-.13)
    anchor('po_grid', -1.02+.0, -.25, .85+.2+3*.34); anchor('po_capsule', -1.75, -.22, 1.12)
    with part('po_send', -1.75, -.42, .72): cyl(.07, .04, 0, -.04, 0, 'brass_dark', 24, 'y'); lathe([(0, -.03), (.045, -.02), (.05, 0)], 0, -.04, 0, 'red_paint', 20, 'y')
    view('p5', 'Rohrpost', (0, -2.55, 1.65), (0, 0, 1.5))

def valves():
    """Druckzentrale: 5 Ventile, 4 Manometer."""
    collider(4.6, .9, 2.7, 0, -.4, 0)
    with group('LM'): box(4.6, .12, 2.6, 0, -.06, .1, 'green_paint', .02); box(4.7, .95, .12, 0, -.47, 0, 'granite', .015)
    with group('VC'):
        bolts([(-2.2+k*.4, -.13, z) for k in range(12) for z in (.2, 2.6)], .02, 'iron')
        for z, r in ((.45, .1), (1.52, .07)): tube([(-2.25, -.38, z), (2.25, -.38, z)], r, 'copper', 14); [cyl(r+.035, .05, -2.0+k*.8, -.38, z, 'brass_dark', 16, 'x') for k in range(6)]
        for k in range(5):
            x = -1.72+k*.86; tube([(x, -.38, .45), (x, -.38, 1.52)], .055, 'copper', 12); cyl(.1, .17, x, -.38, .93, 'brass_dark', 18); cyl(.05, .16, x, -.6, 1.015, 'brass', 14, 'y'); cyl(.075, .03, x, -.38, .88, 'brass', 18); cyl(.075, .03, x, -.38, 1.12, 'brass', 18)
        for k in range(4):
            x = -1.5+k*1.0; tube([(x, -.38, 1.52), (x, -.38, 1.75), (x, -.2, 1.9)], .035, 'copper', 10, bend=.1)
            with at(x, -.2, 2.1): lathe([(.27, .06), (.3, 0), (.3, -.06), (.27, -.09), (.25, -.05), (0, -.05)][::-1], mat='brass', axis='y', n=40)
    for k in range(5):
        x = -1.72+k*.86
        with part(f'vl{k}', x, -.65, 1.015): handwheel(.15, 'red_paint', 5)
        canvas(f'vl{k}', .26, .13, x, -.5, .69)
        with group('VC'): box(.29, .02, .155, x, -.48, .615, 'brass', .006)
    for k in range(4):
        x = -1.5+k; canvas(f'ga{k}', .5, .5, x, -.252, 2.1)
        with part(f'ga{k}_n', x, -.268, 2.1): plate([(-.008, -.05), (.008, -.05), (.002, .19), (-.002, .19)], [], .004, 'red_paint'); cyl(.018, .012, 0, -.01, 0, 'brass', 14, 'y')
    view('p6', 'Druckverteilung', (0, -3.1, 1.6), (0, 0, 1.35))

def clockwork():
    """Uhrwerk-Schautafel in der Werkstatt (Zahnradmodul .01 -> 12 Zähne = Ø .12 m)."""
    collider(2.9, .5, 2.5, 0, -.2, 0)
    with group('LM'): box(2.9, .1, 2.0, 0, -.05, .5, 'darkwood', .02); box(3.0, .5, .5, 0, -.25, 0, 'mahogany', .02); box(3.05, .55, .05, 0, -.27, .5, 'marble', .012)
    with group('VC'):
        plate(rect(-1.36, .64, 1.36, 2.4), [rect(-1.27, .73, 1.27, 2.31)], .05, 'brass', y=-.15); box(2.56, .02, 1.6, 0, -.105, .72, 'brass_dark', .003); bolts([(sx*1.31, -.16, z) for sx in (-1, 1) for z in (.72, 1.2, 1.7, 2.3)], .014)
    anchor('gw_board', 0, -.16, 1.5); canvas('gw_info', .62, .3, -.92, -.13, 2.1)
    with part('gw_lever', 1.12, -.14, .95): cyl(.05, .05, 0, -.05, 0, 'brass_dark', 20, 'y'); tube([(0, -.05, 0), (0, -.09, 0), (0, -.13, .2)], .014, 'steel', 8, bend=.03); lathe([(0, -.03), (.03, -.015), (.03, .015), (0, .03)], 0, -.13, .22, 'red_paint', 14)
    view('p3', 'Uhrwerk', (0, -2.3, 1.6), (0, 0, 1.5))

def signal_station():
    """Signallampe am Rosenfenster (Vorderseite -Y, Lampe zeigt nach +Y)."""
    collider(1.3, .7, 1.1, 0, 0, 0)
    with group('LM'): box(1.3, .7, .12, 0, 0, 0, 'granite', .015); box(1.15, .56, .8, 0, 0, .12, 'mahogany', .025, 3)
    with group('VC'):
        with at(0, -.05, .93, rx=22): box(1.2, .55, .05, 0, 0, 0, 'brass', .012)
        cyl(.04, .7, 0, .22, .9, 'brass', 16); ring(.24, .02, 0, .22, 1.75, 'brass', 32, 8, 'x')
        with at(0, .22, 1.75, rx=8): lathe([(0, -.24), (.1, -.23), (.17, -.16), (.2, 0), (.2, .22), (.23, .24), (.23, .28), (.19, .28)], mat='brass_dark', axis='y', n=32); lathe([(0, .2), (.19, .24)], mat='lamp_teal', axis='y', n=32); [box(.012, .02, .38, -.15+k*.06, .25, -.19, 'iron', 0) for k in range(6)]
    with at(0, -.05, .98, rx=22):
        with at(0, 0, .008, rx=-90): canvas('sl_tape', .95, .13, 0, 0, .15)
        for n, x, m, r in (('short', -.33, 'porcelain', .045), ('long', -.13, 'porcelain', .045), ('gap', .07, 'brass', .035), ('clear', .24, 'brass', .035), ('send', .42, 'red_paint', .05)):
            with part('sl_'+n, x, -.08, .005): cyl(r+.012, .015, 0, 0, 0, 'brass_dark', 22); lathe([(r, .015), (r, .035), (r-.008, .045), (0, .048)], mat=m, n=22)
        with at(0, 0, .004, rx=-90): canvas('sl_lbl', 1.05, .07, .045, 0, -.185)
    view('p7', 'Signallampe', (0, -1.15, 1.75), (0, .1, 1.1))

def console():
    """Hauptpult des Stationsmechanismus."""
    collider(2.7, .95, 1.15, 0, 0, 0)
    with group('LM'): box(2.7, .95, .14, 0, 0, 0, 'granite', .02); box(2.5, .8, .8, 0, 0, .14, 'mahogany', .03, 3); [box(.05, .84, .7, x, 0, .18, 'brass', .01) for x in (-1.0, -.35, .35, 1.0)]
    with group('VC'):
        with at(0, 0, .97, rx=20): box(2.6, .92, .06, 0, 0, 0, 'brass', .015); plate(rect(-1.27, -.43, 1.27, .43), [rect(-1.24, -.4, 1.24, .4)], .01, 'brass_dark', 'xy', y=.07)
        [(lathe([(0, 0), (.11, 0), (.11, .04), (.03, .08), (.03, .3), (.06, .32)], q, .3, 1.12, 'brass', 20), lathe([(.05, .32), (.15, .35), (.17, .41), (.12, .49), (0, .52)], q, .3, 1.12, 'bulb', 20)) for q in (-1.12, 1.12)]
    lamp(-1.12, .1, 1.7, 9, WARM, .1, .5); lamp(1.12, .1, 1.7, 9, WARM, .1, .5)
    with at(0, 0, 1.035, rx=20):
        with group('VC'): ring(.27, .018, -.62, 0, 0, 'brass_dark', 40, 8, 'z'); ring(.18, .015, .02, .06, 0, 'brass_dark', 32, 8, 'z'); box(.2, .1, .02, .02, -.27, 0, 'black', .005)
        with at(-.62, 0, .004, rx=-90): canvas('co_clock', .52, .52)
        with part('co_h', -.62, 0, .015): plate([(-.01, -.03), (.01, -.03), (.017, .09), (0, .15), (-.017, .09)], [], .004, 'black', 'xy', y=.004)
        with part('co_m', -.62, 0, .022): plate([(-.007, -.04), (.007, -.04), (.01, .13), (0, .22), (-.01, .13)], [], .004, 'black', 'xy', y=.004); cyl(.016, .012, mat='brass')
        for n, x in (('co_tm', -.75), ('co_tp', -.49)):
            with part(n, x, -.345, 0): cyl(.035, .03, mat='brass_dark')
        with part('co_dest', .02, .06, .004):
            with at(0, 0, .006, rx=-90): quad(.33, .33)
        with part('co_turn', .02, .06, .01): cyl(.03, .03, mat='brass'); box(.02, .1, .02, 0, 0, .02, 'brass', .005)
        with part('co_slot', .02, -.27, .015): box(.15, .018, .012, 0, 0, 0, 'black', .001); 
        with at(.02, -.27, .024, rx=-90): canvas('co_slot', .19, .035, 0, 0, .035)
        for k in range(4):
            x = .42+k*.22
            with group('VC'): box(.07, .5, .012, x, .03, -.002, 'black', .003)
            with part(f'co_l{k}', x, .03, -.04): box(.022, .022, .22, 0, 0, 0, 'steel', .006); lathe([(0, -.035), (.03, -.02), (.034, .0), (.03, .02), (0, .035)], 0, 0, .24, 'mahogany', 16)
            with at(x, -.32, .006, rx=-90): canvas(f'co_l{k}', .13, .13)
    view('p8', 'Stationsmechanismus', (0, -1.35, 2.1), (0, .1, 1.05))

def board_big():
    """Anzeigetafel über der Westwand, Mitte."""
    with group('LM'): box(5.0, .22, 2.3, 0, -.11, 4.62, 'mahogany', .04, 3); plate(rect(-2.42, 4.72, 2.42, 6.82), [rect(-2.3, 4.84, 2.3, 6.7)], .06, 'brass', y=-.27)
    canvas('board', 4.6, 1.86, 0, -.235, 5.77)
    for x in (-1.6, 0, 1.6):
        with group('VC'): tube([(x, -.1, 6.95), (x, -.5, 7.05), (x, -.6, 6.95)], .015, 'brass', 8, bend=.1); lathe([(.02, .1), (.1, 0), (.09, 0), (.015, .09)], x, -.6, 6.88, 'brass', 18); lathe([(0, 0), (.035, .02), (.03, .07)], x, -.6, 6.88, 'bulb', 10)
        lamp(x, -.62, 6.82, 6, WARM, .05, .35)

def armchair(x, y, rz, model='ArmChair_01'): 
    with group('VC'): prop(model, x, y, 0, rz, faces=3600)
def paper(name, w=.21, h=.29, x=0, y=0, z=0, rz=0, lay=True):
    """Dokument zum Aufheben/Lesen."""
    with at(x, y, z, rz):
        with part('doc_'+name):
            with at(0, 0, .003, rx=-90 if lay else 0): quad(w, h, mat='canvas_paper')

def furnish_hall():
    z = 'hall'
    with group('LM', z):
        # Sockel mit bronzenem Wal
        with at(0, -7.2, 0):
            for r, h, zz in ((1.5, .16, 0), (1.35, .16, .16)): cyl(r, h, z=zz, mat='granite', n=8, b=.02)
            cyl(.62, .5, z=.32, mat='marble', n=32, b=.03); ring(.63, .02, 0, 0, .5, 'brass', 40, 8, 'z'); collider(1.9, 1.9, .9)
            lathe([(1.02, .32), (1.02, .56), (1.3, .56), (1.33, .5), (1.33, .32)][::-1], mat='mahogany', n=8, smooth=False)
            for k in range(8):
                with at(rz=22.5+k*45), group('VC'): box(.36, .92, .13, 1.12, 0, .55, 'velvet', .045, 3)
        # Informationsschalter
        with at(5.9, -9.2, 0, rz=-90):
            pass
        # Teppichläufer
        for y in (-12.0, -3.4, .4): pass
    with group('VC', z):
        prop('bronze_whale_statue', 0, -7.2, .82, 140, 1.5, 3800, col=False)
        # Sitznischen an den großen Rundfenstern
        for sx in (-1, 1):
            for y in (-12.1, 13.0):
                with at(sx*6.55, y, 0):
                    with group('LM'): lathe([(0, .0), (1.55, .0), (1.6, .012), (0, .018)][::1], mat='velvet_teal' if y < 0 else 'velvet', n=48)
                    prop('ArmChair_01', sx*.1, -1.0, .015, 180+sx*25-0, faces=3600); prop('ArmChair_01', sx*.1, 1.0, .015, -sx*25, faces=3600)
                    prop('round_wooden_table_01', 0, 0, .015, 20, .85, 1500) 
                    prop('potted_plant_02' if y < 0 else 'potted_plant_01', sx*.95, -1.65 if y > 0 else 1.7, 0, 60*sx, .95, 9000)
        prop('Sofa_01', -7.05, -8.0+.0, 0, 90, faces=3200) if False else None
        for x, y, rz in ((7.35, -7.9, -90),): prop('Sofa_01', x, y, 0, rz, faces=3300)
        prop('side_table_01', 7.5, -6.75-.0, 0, -90, faces=1500) if False else None
        prop('vintage_grandfather_clock_01', -7.4, 9.7, 0, 90, faces=6000); prop('marble_bust_01', 7.45, 9.7, 1.1, -90, 1.15, 5000, col=False)
        with at(7.45, 9.7, 0), group('LM'): cyl(.27, .1, mat='granite', n=24); cyl(.2, .92, z=.1, mat='marble', n=24); cyl(.27, .08, z=1.02, mat='marble', n=24); collider(.5, .5, 1.5)
        for x, y, r in ((-2.2, -14.2, 0), (2.2, -14.2, 90), (-3.1, 14.2, 40), (3.1, 14.2, 200)): 
            prop('potted_plant_01', x, y, .0, r, 1.1, 9000)
        prop('hand_truck', -6.9, -5.35, 0, 115, 1, 4000); 
        # Gepäck in der Halle
        prop('vintage_suitcase', -6.35, -1.0+.0, 0, 75, .8, 5000)
        prop('lifebuoy', 5.6+1.0, -14.72, 1.62, 0, .9, 3000, col=False, rx=0)
        # Kronleuchter
        for y in (-10.8, -3.2, 1.6):
            d = prop('Chandelier_03', 0, y, 6.75, 0, 2.3, 9000, col=False); tube([(0, y, 9.0), (0, y, 10.85)], .02, 'brass', 8); cyl(.16, .05, 0, y, 10.78, 'brass', 24)
            for k in range(3): lamp(.7*math.cos(k*2.1), y+.7*math.sin(k*2.1), 7.55, 95, (1, .72, .42), .25, 0)
            for k in range(8): info['halos'].append([*gl(Vector((.78*math.cos(k*pi/4), y+.78*math.sin(k*pi/4), 7.95))), .5])
        for sx in (-1, 1):
            d = prop('lantern_chandelier_01', sx*4.7, 12.7, 4.2, 0, 1.1, 5000, col=False); tube([(sx*4.7, 12.7, 5.1), (sx*4.7, 12.7, 9.9)], .012, 'brass', 6); lamp(sx*4.7, 12.7, 4.6, 50, WARM, .1, .7)
    # Plakate
    with group('VC', z):
        for name, sgn, y, w, h in (('poster0', -1, 9.95-.0, 0, 0),): pass
        for name, sx, y in (('poster1', 1, -9.0+.0, ), ('poster2', -1, -.35)): pass
    for nm, sx, y, zz in (('poster0', -1, .6, 1.95), ('poster1', -1, -.5, 1.95), ('poster2', -1, 1.7, 1.95), ('poster3', 1, 8.95+.0, -9)):
        if zz < 0: continue
        with at(sx*(W-.1), y, zz, rz=-90*sx):
            if nm == 'poster2':
                with group('VC'): box(.56, .02, .8, 0, .03, -.4, 'black', .002)
                with part('sec_poster', -.38, -.01, 0): plate(rect(0, -.52, .76, .52), [rect(.03, -.49, .73, .49)], .03, 'brass', y=-.02); 
                canvas('poster2', .7, .98, 0, -.012, 0); anchor('sec_poster', 0, 0, -.2)
            else:
                with group('VC'): plate(rect(-.38, -.52, .38, .52), [rect(-.35, -.49, .35, .49)], .03, 'brass', y=-.03)
                canvas(nm, .7, .98, 0, -.012, 0)
    # Informationsschalter an der Ostwand Süd (y -9.2 bis -6)
    furnish_more()
    # Aussichtsfernrohr am Ostfenster Nord
    with at(4.9, 12.0, 0, rz=-35):
        collider(.5, .5, 1.5)
        with group('VC'): 
            for k in range(3): a = 2*pi*k/3; tube([(0, 0, 1.25), (.38*math.cos(a), .38*math.sin(a), 0)], .022, 'mahogany', 8)
            cyl(.05, .12, 0, 0, 1.22, 'brass')
            with at(0, 0, 1.42, rx=8): lathe([(0, -.45), (.028, -.45), (.028, -.3), (.04, -.29), (.04, .05), (.055, .06), (.055, .5), (.065, .5), (.065, .56), (0, .55)], mat='brass', axis='y', n=20)
        with part('sec_scope', 0, 0, 1.42): lathe([(0, -.47), (.036, -.46), (.036, -.42)], mat='black', axis='y', n=16)
        view('scope', 'Aussichtsfernrohr', (0, -1.1, 1.6), (0, .5, 1.45))

def ropes(pts):
    for x, y in pts: cyl(.15, .03, x, y, 0, 'brass', 20); cyl(.022, .95, x, y, .02, 'brass', 12); lathe([(0, -.04), (.035, -.02), (.035, .02), (0, .04)], x, y, .99, 'brass', 14); collider(.2, .2, 1, x, y)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): tube([(x0+(x1-x0)*t/8, y0+(y1-y0)*t/8, .9-.28*math.sin(pi*t/8)) for t in range(9)], .022, 'velvet', 8)
def banner(h=2.6, w=.8, mat='velvet_teal'):
    """Hängendes Banner mit Goldrand; Wand bei y=0."""
    tube([(-w/2-.08, -.14, 0), (w/2+.08, -.14, 0)], .018, 'brass', 8); [lathe([(0, -.03), (.03, 0), (0, .03)], s*(w/2+.1), -.14, 0, 'brass', 12, 'x') for s in (-1, 1)]; [tube([(s*w*.3, 0, .0), (s*w*.3, -.14, 0)], .012, 'brass', 6) for s in (-1, 1)]
    def fold(x): return -.13-.018*math.sin(x*26)
    bm = bmesh.new(); n = 24; top = [bm.verts.new((-w/2+w*k/n, fold(-w/2+w*k/n), 0)) for k in range(n+1)]; bot = [bm.verts.new((-w/2+w*k/n, fold(-w/2+w*k/n)*1.05, -h+abs(k-n/2)/(n/2)*.35)) for k in range(n+1)]
    for k in range(n): bm.faces.new((top[k], bot[k], bot[k+1], top[k+1])).smooth = True
    commit(bm, mat); tube([(-w/2+w*k/n, fold(-w/2+w*k/n)*1.05, -h+abs(k-n/2)/(n/2)*.35) for k in range(n+1)], .014, 'brass', 6)
    ring(.2, .014, 0, -.16, -h*.45, 'brass', 28, 6); ring(.12, .01, 0, -.16, -h*.45, 'brass', 24, 6); [box(.012, .012, .16, .16*math.sin(a), -.16, -h*.45+.16*math.cos(a)-.08, 'brass', 0) for a in (0, 2.09, 4.19)]
def bench(x, y, rz):
    with at(x, y, 0, rz=rz):
        collider(2.2, 1.0, 1.05); box(2.2, .12, 1.05, 0, 0, 0, 'mahogany', .03, 3); box(2.26, .16, .05, 0, 0, 1.05, 'brass', .015)
        for s in (-1, 1):
            box(2.1, .42, .1, 0, s*.28, .34, 'mahogany', .015); box(2.06, .4, .1, 0, s*.28, .44, 'leather', .04, 3)
            for x_ in (-1.0, 0, 1.0): box(.07, .4, .34, x_, s*.28, 0, 'mahogany', .012)
            for k in range(5): box(.36, .05, .34, -.82+k*.41, s*.085, .62, 'leather', .03, 3)
def furnish_more():
    # Doppelbänke, Absperrkordeln, Teppiche
    for x, y in ((-3.6, -2.9), (3.6, -2.9), (-3.6, 9.8-.4), (3.6, 9.4)): bench(x, y, 90)
    for x, y in ((-3.6, -11.2), (3.6, -11.2)): bench(x, y, 0)
    ropes([(-5.0, -9.5), (-5.0, -8.0), (-5.0, -6.6)]); ropes([(2.3, 5.2), (3.05, 7), (2.3, 8.8)]); ropes([(-2.3, 5.2), (-3.05, 7), (-2.3, 8.8)])
    with group('LM'):
        box(2.4, 5.4, .014, 0, -11.9, 0, 'velvet', .004, 1); box(2.55, 5.55, .008, 0, -11.9, 0, 'brass_dark', .002, 1); box(2.4, 5.0, .014, 0, -2.2, 0, 'velvet', .004, 1); box(2.55, 5.15, .008, 0, -2.2, 0, 'brass_dark', .002, 1)
        # Auskunftspult Südost
        with at(5.2, -14.25, 0, rz=180):
            collider(2.6, 1.0, 1.15); box(2.6, .7, 1.05, 0, 0, 0, 'mahogany', .03, 3); box(2.75, .85, .06, 0, 0, 1.05, 'marble', .015); [box(.05, .74, 1.0, x, 0, .02, 'brass', .01) for x in (-1.2, -.4, .4, 1.2)]
        # Zeitungskiosk Südwest
        with at(-5.2, -14.6, 0, rz=180):
            collider(2.2, .7, 2.3); box(2.2, .6, .9, 0, 0, 0, 'mahogany', .02); box(2.2, .08, 1.3, 0, .24, .9, 'mahogany', .01); [box(2.1, .3, .03, 0, .1, z, 'brass_dark', .004) for z in (1.15, 1.5, 1.85)]; box(2.4, .75, .12, 0, -.03, 2.2, 'mahogany', .03); [box(.06, .5, 1.3, s*1.07, 0, .9, 'mahogany', .01) for s in (-1, 1)]
    with group('VC'):
        with at(5.2, -14.25, 1.11, rz=180): prop('CashRegister', 0, 0) if False else None; prop('vintage_oil_lamp', -1.0, .05, 0, 0, .75, 3500, col=False); prop('book_encyclopedia_set_01', .1, .15, 0, 4, .8, 3000, col=False); prop('Megaphone_01', .95, .05, 0, -30, .9, 2500, col=False); lamp(-1.0, -.1, .4, 8, WARM, .05, .4)
        with at(-5.2, -14.6, 0, rz=180):
            for z in (1.18, 1.53, 1.88):
                for k in range(7): 
                    with at(-.9+k*.3, .06, z, rx=-14): box(.22, .012, .28, mat='paper', b=0); box(.18, .004, .05, 0, -.007, .2, ['red_paint', 'blue_paint', 'green_paint', 'black'][k % 4], 0); box(.18, .004, .09, 0, -.007, .06, ['brass_dark', 'leather', 'blue_paint'][k % 3], 0)
            for k in range(3): box(.4, .3, .1+.05*k, -.7+k*.7, -.08, .9, 'paper', .004, 1)
        prop('vintage_suitcase', 5.0, -3.4, 0, 100, .8, 4000); prop('vintage_suitcase', -4.75, 9.0, 0, 265, .8, 4000); prop('wooden_crate_01', -7.3, 3.2, 0, 0, .9, 1500); prop('wine_barrel_01', 7.3, 3.45, 0, 0, .8, 1800)
        for x, y, r in ((-7.35, -5.6, 0), (7.35, -2.3, 90), (7.35, 4.4, 10), (-7.35, 4.35, 60), (-7.35, 7.65, 200), (7.35, 7.65, 120), (1.9, 14.3, 0), (-1.9, 14.3, 80)):
            if (x, y) == (-7.35, -5.6): continue
            lathe([(0, 0), (.2, 0), (.22, .05), (.17, .1), (.26, .42), (.29, .44), (.27, .46), (.23, .44), (.2, .4), (0, .4)], x, y, 0, 'brass', 28); prop('potted_plant_02', x, y, .12, r, .95, 6500)
    # Banner zwischen den Fenstern
    for sx in (-1, 1):
        for y in (-10.1, 11.35):
            with at(sx*W, y if sx > 0 or y > 0 else y, 7.1, rz=-90*sx), group('VC'): banner(2.5, .7, 'velvet_teal' if y < 0 else 'velvet')
    with at(0, -L, 7.1, rz=180), group('VC'):
        for x in (-5.05, 5.05): banner(2.4, 1.0, 'velvet')
    with at(0, L, 6.9), group('VC'):
        for x in (-7.35, 7.35): pass
    # Globus und Barometer
    with at(4.7, 14.0, 0):
        collider(.8, .8, 1.3); [tube([(0, 0, .55), (.34*math.cos(a), .34*math.sin(a), 0)], .025, 'mahogany', 8) for a in (.5, 2.6, 4.7)]; ring(.4, .018, 0, 0, .95, 'mahogany', 40, 8, 'z'); [tube([(.4*math.cos(a), .4*math.sin(a), .95), (.12*math.cos(a), .12*math.sin(a), .5)], .016, 'mahogany', 8) for a in (.5, 2.1, 3.7, 5.3)]
        with at(0, 0, .95, ry=23), part('spin_globe'): lathe([(.34*math.sin(pi*t/20), -.34*math.cos(pi*t/20)) for t in range(21)], mat='blue_paint', n=36); [lathe([(.342*math.sin(pi*t/10+.02), -.342*math.cos(pi*t/10+.02)), (.342*math.sin(pi*t/10-.02), -.342*math.cos(pi*t/10-.02))][::-1], mat='brass', n=36) for t in (3, 5, 7)]; ring(.36, .012, mat='brass', n=40, m=8); [blob(random.random()*360, random.uniform(-55, 65), random.uniform(8, 22)) for _ in range(9)]
def blob(lon, lat, size):
    with at(rz=lon):
        with at(rx=0, ry=0):
            bm = bmesh.new(); c = bm.verts.new(P_(lat, 0, .343)); vs = []
            for k in range(14): r = size*random.uniform(.6, 1.1); a = 2*pi*k/14; vs.append(bm.verts.new(P_(lat+r*math.sin(a), r*math.cos(a), .3435)))
            for k in range(14): bm.faces.new((c, vs[k], vs[(k+1) % 14])).smooth = True
            commit(bm, 'brass_dark')
def P_(lat, lon, r): a, o = math.radians(lat), math.radians(lon); return (r*math.cos(a)*math.cos(o), r*math.cos(a)*math.sin(o), r*math.sin(a))

def room_shell(name, sx, y0, y1, floor, wall):
    """Nebenraum: Wände, Decke mit Balken, Rundfenster außen."""
    x0, x1 = W+.5, 16.0; h = 3.8
    with group('LM', name):
        for (a, b, c, d) in ((x0-.5, y0, x1, y1),):
            q = rect(min(sx*a, sx*c), b, max(sx*a, sx*c), d); plate(q, [], .2, floor, 'xy', y=-.001 if False else .0)
        cx = sx*(x0+x1)/2; w = x1-x0
        # Decke
        bm = bmesh.new(); v = [bm.verts.new(p) for p in ((sx*x0, y0, h), (sx*x1, y0, h), (sx*x1, y1, h), (sx*x0, y1, h))]; f = bm.faces.new(v if sx < 0 else v[::-1]); bm.normal_update(); 
        if f.normal.z > 0: f.normal_flip()
        commit(bm, 'plaster')
        for k in range(5): box(.18, y1-y0, .22, sx*(x0+.8+k*1.45), (y0+y1)/2, h-.22, 'darkwood', .015)
        ym = (y0+y1)/2
        with at(sx*x1, ym, 0, rz=-90*sx):
            ws = [-2.6, 0, 2.6]; plate(rect(-(y1-y0)/2-.2, -.02, (y1-y0)/2+.2, h), [circle(.72, 40, q, 1.95) for q in ws], .4, wall, y=0)
            for q in ws:
                with at(q, 0, 1.95): round_window(.72, 6)
            box(y1-y0, .05, .18, 0, -.025, 0, 'darkwood', .006); box(y1-y0, .06, .1, 0, -.03, h-.32, 'darkwood', .01)
        for yy, rz in ((y0, 180), (y1, 0)):
            with at(cx, yy, 0, rz=rz): plate(rect(-w/2-.3, -.02, w/2+.3, h), [], .3, wall, y=0); box(w, .05, .18, 0, -.025, 0, 'darkwood', .006); box(w, .06, .1, 0, -.03, h-.32, 'darkwood', .01)
        # Rückseite der Hallenwand
        with at(sx*x0, 0, 0, rz=90*sx):
            X = lambda y: sx*y; d = -4 if y0 < 0 else 6; a = X(d); lo, hi = sorted((X(y0), X(y1)))
            hole = [(a+.95, .001), (a+.95, 2.2)]+[(a+.95*math.cos(t*pi/12), 2.2+.75*math.sin(t*pi/12)) for t in range(1, 12)]+[(a-.95, 2.2), (a-.95, .001)]
            plate(rect(lo, -.02, hi, h), [hole], .02, wall, y=-.02); 
            with at(a, -.02, 0): portal()
        # Türlaibung
        with at(sx*W, -4 if y0 < 0 else 6, 0, rz=-90*sx):
            for s in (-1, 1): box(.03, .5, 2.2, s*.965, .25, 0, 'darkwood', .002, 1)
            lathe([(.95, 0), (.95, .5)], 0, 0, 2.2, 'darkwood', 24, 'y', 180, 360)
def pendant(x, y, z=2.9, p=130, model='metal'):
    tube([(x, y, z+.2), (x, y, 3.8)], .01, 'black', 6); lathe([(.03, .22), (.06, .2), (.08, .14), (.24, .02), (.25, 0), (.235, 0), (.07, .12), (.02, .16)], x, y, z, 'green_paint', 28); 
    with group('VC'): lathe([(0, -.03), (.035, -.02), (.045, .02), (.02, .08)], x, y, z+.03, 'bulb', 12)
    lamp(x, y, z-.05, p, WARM, .06, .6)

def rooms():
    # ---- Gepäckraum (West Süd)
    room_shell('west_s', -1, -8.5, .5, 'woodfloor', 'plaster')
    with group('LM', 'west_s'):
        with at(-12.2, .5, 0): lockers()
        for x in (-10.6, -13.8): pendant(x, -4)
        # Regale mit Koffern
        with at(-12.2, -8.5, 0, rz=180):
            for lvl in (.12, .85, 1.6, 2.35): box(5.6, .7, .05, 0, -.36, lvl, 'darkwood', .008)
            for x in (-2.8, -.95, .95, 2.8): box(.08, .7, 2.6, x, -.36, 0, 'darkwood', .01)
            collider(5.7, .75, 2.6, 0, -.37, 0)
        with at(-14.9, -3.6, 0, rz=90): 
            pass
    with group('VC', 'west_s'):
        with at(-12.2, -8.5, 0, rz=180):
            i = 0; mats = ['leather', 'mahogany', 'green_paint', 'brass_dark', 'blue_paint', 'red_paint', 'leather', 'darkwood']
            for lvl in (.17, .9, 1.65):
                x = -2.65
                while x < 2.4:
                    w = random.uniform(.38, .75); h = random.uniform(.24, .52); 
                    if any(abs(x+w/2-p) < w/2+.06 for p in (-.95, .95)): x += .12; continue
                    luggage(x+w/2, -.36, lvl, w, .5, h, mats[i % 8]); x += w+random.uniform(.04, .16); i += 1
        # 7 beschriftete Gepäckstücke auf dem Boden/Gepäckwagen
        cart(-11.2, -2.3-.3)
        pcs = [(-11.75, -2.6, .42, .62, .4, .42, 'leather', 10), (-11.0, -2.55, .42, .5, .42, .3, 'red_paint', -8), (-11.05, -2.6, .73, .42, .32, .24, 'darkwood', 5), (-13.9, -1.75, 0, .95, .5, .5, 'blue_paint', 12), (-14.6, -2.9, 0, .55, .45, .62, 'mahogany', 80), (-9.5, -6.3, 0, .8, .45, .48, 'green_paint', -75), (-12.9, -5.1, 0, .7, .45, .4, 'leather', 30)]
        for k, (x, y, zz, w, d, h, m, r) in enumerate(pcs):
            with at(x, y, zz, rz=r):
                luggage(0, 0, 0, w, d, h, m); 
                if zz < .1: collider(w, d, h)
                with part(f'tag_{k}', w*.22, -d/2-.012, h*.62):
                    with at(ry=8): quad(.16, .1, mat='canvas'); ring(.012, .003, -.06, -.003, .0, 'brass', 12, 6)
        with at(-14.6, -5.6, 0, rz=90):
            desk = prop('WoodenTable_01', 0, 0, 0, 0, 1.05, 1200); prop('dining_chair_02', .1, -.65, 0, 190, faces=4000); prop('industrial_pipe_lamp', -.7, .15, .57, 30, 1.2, 4000, col=False); prop('book_encyclopedia_set_01', .62, .15, .575, 5, .8, 4000, col=False)
            lamp(-.62, .0, .92, 7, WARM, .04, .35)
            paper('passagierliste', .3, .4, .05, -.05, .585, 8)
        prop('vintage_telephone_wall_clock', -15.9, -7.4, 1.2, 90, 1.1, 5000, col=False)
        prop('wooden_crate_01', -15.2, -.6, 0, 20, 1, 2500); prop('wooden_crate_02', -9.6, -7.6, 0, 80, .9, 2500)
        prop('hand_truck', -15.4, -2.2, 0, 60, 1, 3500)
    # ---- Uhrmacherwerkstatt (West Nord)
    room_shell('west_n', -1, 1.5, 10.5, 'woodfloor', 'plaster_teal')
    with group('LM', 'west_n'):
        with at(-12.2, 10.5, 0): clockwork()
        for x in (-10.8, -13.6): pendant(x, 6.2)
        with at(-12.4, 1.5, 0, rz=180): workbench()
    with group('VC', 'west_n'):
        with at(-12.4, 1.5, 0, rz=180):
            prop('bench_vice_01', -1.55, -.55, .92, 180, 1, 2000, col=False); prop('metal_toolbox', 1.5, -.3, .92, 15, .9, 4000, col=False); prop('mantel_clock_01', .3, -.22, .92, 0, .9, 5000, col=False, rx=0); prop('small_oil_can_01', -.9, -.35, .92, 140, .7, 3000, col=False); prop('industrial_pipe_lamp', .95, -.25, .92, 200, 1.2, 4000, col=False)
            lamp(.95, -.4, 1.28, 7, WARM, .04, .35); prop('magnifying_glass_01', -.25, -.5, .925, 60, 1, 1800, col=False, rx=-88)
            prop('screwdrivers_02', -.55, -.6, .925, 20, 1, 1500, col=False); paper('ilse', .2, .28, .62, -.55, .926, 12)
        prop('vintage_wooden_drawer_01', -15.4, 4.2, 0, 90, .95, 3000); prop('vintage_grandfather_clock_01', -15.55, 8.9, 0, 90, .98, 6000); prop('vintage_cabinet_01', -9.35, 9.3, 0, -90, .9, 9000) if False else prop('vintage_grandfather_clock_01', -9.0, 8.6, 0, -90, 1, 6000)
        with at(-15.4, 4.2, 1.04, rz=90): prop('mantel_clock_01', -.4, 0, 0, 0, 1, 5000, col=False); prop('Lantern_01', .5, .05, 0, 30, 1.1, 5000, col=False)
        prop('wooden_bookshelf_worn', -9.0, 3.1, 0, -90, .85, 3500); prop('dining_chair_02', -12.9, 2.95, 0, 150, faces=4000)
        with at(-15.88, 6.4, 0, rz=90): wall_clocks()
    with group('VC', 'west_n'), at(-12.6, 6.3, 0): tower_clock()
    # ---- Rohrpostamt (Ost Süd)
    room_shell('east_s', 1, -8.5, .5, 'checker', 'plaster')
    with group('LM', 'east_s'):
        with at(12.2, .5, 0): pipe_panel()
        for x in (10.6, 13.8): pendant(x, -4)
        with at(12.2, -8.5, 0, rz=180): pigeonholes()
        with at(12.4, -4.9, 0): counter()
    with group('VC', 'east_s'):
        with at(12.4, -4.9, 0):
            prop('vintage_radio_transceiver', .75, .1, 1.06, 180, .95, 9000, col=False); prop('Megaphone_01', -1.2, .1, 1.06, 40, .8, 3000, col=False); paper('postbuch', .3, .22, -.25, -.12, 1.066, -6); prop('brass_candleholders', -.75, .15, 1.06, 0, .35, 4000, col=False)
        prop('dining_chair_02', 12.4, -5.9, 0, 170, faces=4000); prop('vintage_wooden_drawer_01', 15.4, -5.5, 0, -90, .95, 3000); prop('vintage_oil_lamp', 15.4, -5.9, 1.04, 0, .8, 4000, col=False); lamp(15.4, -5.9, 1.4, 7, WARM, .05, .4)
        prop('bronze_ray_statue', 15.4, -5.1, 1.04, 200, .6, 1800, col=False); prop('wooden_crate_02', 9.4, -.5, 0, 0, .9, 2500); prop('wooden_crate_01', 9.6, -.6, .42, 14, .8, 2500, col=False)
        for k in range(6): r = .045; x = 9.5+k*.0; cyl(r, .24, 9.35+k*.11, -.35, .72 if False else .0, 'brass', 16)
        ceiling_pipes(8.6, 15.9, -.4, 3)
    # ---- Druckzentrale (Ost Nord)
    room_shell('east_n', 1, 1.5, 10.5, 'stonefloor', 'whitetiles')
    with group('LM', 'east_n'):
        with at(12.2, 10.5, 0): valves()
        for x in (10.6, 13.8): pendant(x, 5.6)
        with at(12.2, 1.5, 0, rz=180): tank(-1.7); tank(0); tank(1.7)
    with group('VC', 'east_n'):
        with at(12.0, 5.9, 0): pump()
        prop('Barrel_01', 15.4, 9.6-.9, 0, 0, 1, 1500); prop('Barrel_01', 15.3, 8.0, 0, 70, 1, 1500); prop('metal_toolbox', 9.2, 9.2, 0, 60, 1, 4000)
        with at(15.3, 4.4, 0, rz=-90):
            prop('WoodenTable_01', 0, 0, 0, 0, .95, 1200); paper('druckplan', .42, .3, -.3, -.02, .53, 4); prop('Lantern_01', .55, .08, .52, 0, 1.1, 5000, col=False); prop('tea_set_01', .15, .12, .52, 20, .42, 6000, col=False)
        ceiling_pipes(8.6, 15.9, 10.0, 4); ceiling_pipes(8.6, 15.9, 1.9, 3)
        for k in range(3): tube([(15.8, 3+k*.25, .2), (15.8, 3+k*.25, 3.7)], .06, 'copper', 12)

def tower_clock():
    """Ausgestelltes Turmuhrwerk auf Podest mit Glasplatten-Geländer."""
    collider(2.3, 1.5, 1.7); box(2.4, 1.6, .16, mat='mahogany', b=.03); box(2.2, 1.4, .02, 0, 0, .16, 'velvet_teal', .004)
    for sy in (-.42, .42):
        for sx in (-.95, .95): box(.08, .06, 1.35, sx, sy, .18, 'iron', .012); lathe([(0, -.05), (.05, 0), (0, .06)], sx, sy, 1.58, 'brass', 14)
        for z in (.3, 1.45): box(1.95, .05, .07, 0, sy, z, 'iron', .01)
    for i, (x, y, z, t, m, sp) in enumerate(((-.42, 0, .92, 64, 'brass', 1), (.17, 0, 1.13, 60, 'brass_dark', -1), (.6, 0, .84, 40, 'copper', 1.6), (-.42, .2, .92, 30, 'steel', 1), (.17, -.2, 1.13, 24, 'brass', -1), (.62, .22, 1.24, 20, 'brass', 3))):
        cyl(.018, .9, x, -.45, z, 'steel', 12, 'y')
        with part(f'spin_y{i}_{sp}', x, y, z): gear(t, m, d=.03)
    cyl(.13, .5, -.62, -.25, .42, 'copper', 24, 'y'); [ring(.135, .008, -.62, -.2+k*.05, .42, 'brass', 24, 6) for k in range(9)]
    tube([(.0, .3, 1.45), (.0, .3, .5)], .012, 'steel', 8)
    lathe([(0, -.03), (.13, -.02), (.14, 0), (.13, .02), (0, .03)], 0, .3, .45, 'brass', 28, 'y')
def pump():
    """Druckpumpe mit Schwungrad in der Mitte der Druckzentrale."""
    collider(2.4, 1.3, 1.6); box(2.5, 1.4, .2, mat='granite', b=.03); box(1.0, .8, .75, -.5, 0, .2, 'green_paint', .05, 3); lathe([(.3, 0), (.34, .03), (.34, .55), (.26, .68), (.1, .72), (0, .72)], -.5, 0, .95, 'copper', 32); [ring(.345, 0, -.5, 0, z, 'brass', 32, axis='z', sq=(.03, .05)) for z in (1.02, 1.45)]
    cyl(.05, 1.1, -.1, 0, .85, 'steel', 14, 'x'); box(.2, .3, .6, .25, 0, .2, 'green_paint', .03)
    with part('spin_x0_1', .65, 0, .85, rz=90): ring(.55, 0, mat='red_paint', n=48, sq=(.1, .1)); cyl(.09, .18, 0, -.09, 0, 'brass', 24, 'y'); [tube([(0, 0, 0), (.5*math.cos(a), 0, .5*math.sin(a))], .03, 'red_paint', 8, False) for a in [k*pi/3 for k in range(6)]]
    tube([(-.9, .2, .8), (-1.1, .2, .8), (-1.1, .2, 3.45)], .055, 'copper', 12, bend=.15); tube([(-.9, -.2, .5), (-1.15, -.2, .5), (-1.15, -.2, .2)], .055, 'brass', 12, bend=.1)
    for x, z in ((-.75, .72), (-.35, .72)):
        with at(x, -.41, z): lathe([(.09, .02), (.1, -.02), (.085, -.035), (.075, -.015), (0, -.015)][::-1], mat='brass', axis='y', n=24); lathe([(0, -.017), (.075, -.017)], mat='porcelain', axis='y', n=24); box(.006, .003, .06, 0, -.02, 0, 'black', 0, ry=x*100)
def luggage(x, y, z, w, d, h, mat):
    with at(x, y, z, rz=random.uniform(-4, 4)):
        box(w, d, h, mat=mat, b=.025, seg=3); 
        for s in (-1, 1): box(.035, d+.012, h+.012, s*w*.3, 0, -.004, 'leather' if mat != 'leather' else 'darkwood', .006, 1); box(.045, .012, .05, s*w*.3, -d/2-.01, h*.6, 'brass', .004, 1)
        tube([(-.08, -d/2, h*.68), (-.07, -d/2-.035, h*.68), (.07, -d/2-.035, h*.68), (.08, -d/2, h*.68)], .009, 'leather', 6)
        for sx in (-1, 1):
            for zz in (0, h-.05): box(.05, .02, .05, sx*(w/2-.022), -d/2+.004, zz, 'brass_dark', .006, 1)
def cart(x, y):
    with at(x, y, 0):
        box(1.7, .75, .06, 0, 0, .34, 'mahogany', .012); collider(1.7, .75, .95)
        for sx in (-1, 1):
            for sy in (-1, 1): ring(.13, .02, sx*.62, sy*.33, .15, 'iron', 24, 8); [tube([(sx*.62, sy*.33, .15), (sx*.62+.12*math.cos(a), sy*.33, .15+.12*math.sin(a))], .008, 'iron', 6, False) for a in (0, 1.26, 2.5, 3.77, 5.03)]
            tube([(sx*.62, -.33, .15), (sx*.62, .33, .15)], .015, 'steel', 8); tube([(sx*.82, -.32, .4), (sx*.82, -.32, 1.0), (sx*.82, .32, 1.0), (sx*.82, .32, .4)], .018, 'brass', 10, bend=.1)
def workbench():
    collider(4.2, .8, .95, 0, -.4, 0); box(4.2, .8, .07, 0, -.4, .85, 'woodfloor', .012); box(4.0, .7, .05, 0, -.4, .2, 'darkwood', .008)
    for x in (-2.0, -.7, .7, 2.0): box(.1, .7, .85, x, -.4, 0, 'darkwood', .012)
    box(4.2, .04, 1.1, 0, -.02, 1.3, 'darkwood', .008)
    with group('VC'):
        for k, (t, m) in enumerate(((10, 'brass'), (16, 'steel'), (20, 'copper'), (14, 'brass'), (28, 'brass_dark'), (12, 'steel'), (22, 'brass'))):
            with at(-1.75+k*.52, -.06, 1.95+(.12 if k % 2 else 0), ry=k*13): gear(t, m, d=.015)
        for k in range(6): cyl(.05, .1+.02*(k % 3), -1.6+k*.62, -.32, .25, ['brass', 'glass', 'copper'][k % 3], 16)
        for m_, x, rx in (('cross_pein_hammer', -1.2, 0), ('adjustable_wrench', -.85, 0), ('pipe_wrench', -.5, 0)): prop(m_, x, -.07, 1.42, 0, .9, 1500, col=False)
def wall_clocks():
    with group('VC'):
        for k in range(5):
            x, z, r = [(.9, 2.95, .25), (.9, 2.4, .16), (.9, 1.9, .2), (-1.7, 2.9, .2), (-1.7, 2.25, .25)][k]
            with at(x, 0, z):
                lathe([(r-.03, -.02), (r-.03, -.05), (r, -.05), (r+.02, 0)], mat=['brass', 'mahogany', 'brass_dark', 'copper', 'brass'][k], axis='y', n=32); lathe([(0, -.022), (r-.025, -.022)], mat='porcelain', axis='y', n=32)
                for a in range(12): 
                    with at(0, -.026, 0, ry=a*30): box(.006, .002, r*.12, 0, 0, r*.72, 'black', 0)
                for a, l in ((k*47, .5), (k*131+40, .7)):
                    with at(0, -.03, 0, ry=a): box(.01, .003, r*l, 0, 0, 0, 'black', 0)
def pigeonholes():
    collider(5.4, .5, 2.7, 0, -.24, 0); box(5.4, .04, 2.6, 0, -.03, .05, 'darkwood', .005)
    for r in range(8): box(5.4, .42, .03, 0, -.23, .3+r*.335, 'mahogany', .005, 1)
    for c in range(14): box(.03, .42, 2.4, -2.68+c*.4125, -.23, .3, 'mahogany', .005, 1)
    box(5.44, .46, .3, 0, -.23, 0, 'mahogany', .015)
    with group('VC'):
        for r in range(7):
            for c in range(13):
                x, z = -2.474+c*.4125, .333+r*.335; box(.12, .008, .035, x, -.445, z-.034, 'brass', .002, 1); q = random.random()
                if q < .62:
                    for j in range(random.randint(1, 5)):
                        with at(x+random.uniform(-.06, .06), -.24, z+j*.014, rz=random.uniform(-10, 10)): box(.22, .3, .008, mat='paper', b=0)
                elif q < .74: cyl(.04, .26, x, -.38, z+.045, 'brass', 14, 'y')
def counter():
    collider(3.4, .7, 1.05); box(3.4, .7, .1, 0, 0, 0, 'granite', .01); box(3.3, .6, .9, 0, 0, .1, 'mahogany', .02, 3); box(3.5, .78, .05, 0, 0, 1.0, 'marble', .012)
    for k in range(5): plate(rect(-1.5+k*.62, .2, -1.5+k*.62+.52, .88), [rect(-1.45+k*.62, .25, -1.45+k*.62+.42, .83)], .02, 'brass', y=-.32)
def tank(x):
    with at(x, -.7, 0):
        collider(1.2, 1.2, 2.6); cyl(.6, .15, mat='granite', n=32); lathe([(0, .15), (.5, .15), (.56, .25), (.56, 2.0), (.5, 2.2), (.3, 2.38), (0, 2.42)], mat='copper', n=36)
        for z in (.4, 1.15, 1.9): ring(.565, 0, 0, 0, z, 'brass', 36, axis='z', sq=(.03, .08))
        with group('VC'):
            for z in (.4, 1.15, 1.9): bolts([(.59*math.cos(2*pi*k/16), .59*math.sin(2*pi*k/16), z) for k in range(16)], .014, axis='z')
            with at(0, -.58, 1.52): lathe([(.13, .03), (.14, -.02), (.12, -.04), (.11, -.02), (0, -.02)][::-1], mat='brass', axis='y', n=24); lathe([(0, -.022), (.11, -.022)], mat='porcelain', axis='y', n=24)
            tube([(0, 0, 2.4), (0, 0, 3.3), (0, .6, 3.3)], .06, 'copper', 12, bend=.2)
def ceiling_pipes(x0, x1, y, n):
    for k in range(n):
        tube([(x0, y+k*.16, 3.45), (x1, y+k*.16, 3.45)], .05, ['copper', 'brass', 'steel', 'copper'][k], 10)
        for j in range(4): cyl(.07, .04, x0+1+j*1.8, y+k*.16, 3.45, 'brass_dark', 14, 'x')

def shaft():
    """Aufzugsschacht und gläserne Kabine unter der Luke."""
    with group('LM', 'shaft'), at(0, 7, 0):
        lathe([(1.85, 0), (1.85, -9)], mat='steel', n=48); 
        for k in range(8): ring(1.8, .05, 0, 0, -.8-k*1.05, 'brass', 48, 8, 'z')
        for k in range(4): a = pi/4+k*pi/2; box(.1, .1, 9, 1.72*math.cos(a), 1.72*math.sin(a), -9, 'brass_dark', .01)
        for k in range(4): lamp(1.6*math.cos(k*pi/2), 1.6*math.sin(k*pi/2), -1.4-k*1.5, 14, (.6, .9, 1), .08, .5)
        lathe([(0, -9), (1.85, -9)], mat='iron', n=48)
    with part('cabin', 0, 7, -3.4):
        cyl(1.6, .12, z=-.12, mat='marble', n=48); ring(1.6, 0, 0, 0, -.05, 'brass', 48, axis='z', sq=(.1, .18)); ring(1.56, 0, 0, 0, 2.7, 'brass', 48, axis='z', sq=(.12, .14))
        lathe([(1.56, 2.75), (1.2, 3.05), (.6, 3.2), (0, 3.25)], mat='brass_dark', n=48); lathe([(0, 2.85), (.3, 2.83), (.34, 2.8), (.0, 2.72)], mat='bulb', n=24)
        for k in range(12):
            a = 2*pi*(k+.5)/12
            if k in (8, 9): 
                pass
            tube([(1.56*math.cos(a), 1.56*math.sin(a), 0), (1.56*math.cos(a), 1.56*math.sin(a), 2.7)], .025, 'brass', 8)
        ring(1.5, .025, 0, 0, 1.0, 'brass', 48, 8, 'z')
        for k in range(12):
            if k in (8,): continue
            a0 = 360*(k+.5)/12+2; lathe([(1.55, .05), (1.55, 2.62)], mat='glass', n=6, a0=a0, a1=a0+26)
        with at(1.2, 0, 0, rz=-90): box(.4, .25, 1.05, mat='brass_dark', b=.02); lathe([(0, 0), (.05, 0), (.05, .03), (0, .05)], 0, 0, 1.05, 'red_paint', 16)

def dynamics():
    """Lose, physikalisch bewegliche Kleinteile."""
    D = [('dyn_ball', None), ]
    P = [('book_encyclopedia_set_01', -14.5, 5.3, 1.0, 0, .9, 3000), ('Lantern_01', 9.0, 7.6, .02, 0, 1.1, 5000), ('wooden_crate_01', 13.6, 3.2, 0, 25, .55, 1500), ('wooden_crate_01', 14.1, 3.3, 0, 60, .5, 1500), ('metal_toolbox', -10.0, 5.0, 0, 30, .9, 3000),
         ('seadogs_compass', 6.5, -12.1, .75, 0, 1.4, 1500), ('brass_vase_01', 6.35, 13.05, .75, 0, .5, 1500), ('Camera_01', -6.6, 13.0, .75, 30, 1, 4000)]
    for i, (m, x, y, z, rz, s, f) in enumerate(P): 
        with part(f'dyn_{i}', x, y, z, rz): _add_scaled(m, s, f)
    with group('VC', 'hall'):
        pass
    for i, (x, y, m) in enumerate(((-6.9, -10.2, 'leather'), (6.9, 10.9, 'red_paint'), (-9.4, -1.4, 'mahogany'))):
        with part(f'dyn_s{i}', x, y, .0, 20*i): luggage(0, 0, 0, .5, .22, .36, m)
def _add_scaled(m, s, f):
    import lib
    me, d = ph(m, f); lib._frame[-1] = Matrix.Scale(s, 4); lib._add(me)

def items():
    """Bibliothek: Gegenstände und Bauteile, außerhalb des Raumes; der Code klont sie."""
    with at(0, 0, -60):
        x = [0]
        def lib_(name):
            x[0] += 3; return part('lib_'+name, x[0], 0, 0)
        for t, m in ((12, 'steel'), (18, 'copper'), (24, 'brass'), (30, 'copper'), (36, 'brass')):
            with lib_(f'gear{t}'): gear(t, m)
        with lib_('pipe_I'): tube([(-.17, 0, 0), (.17, 0, 0)], .052, 'glass', 14, False); [cyl(.066, .03, s*.17-(.03 if s > 0 else 0), 0, 0, 'brass', 18, 'x') for s in (-1, 1)]; tube([(-.14, .04, 0), (.14, .04, 0)], .012, 'brass_dark', 6)
        with lib_('pipe_L'): tube([(-.17, 0, 0), (0, 0, 0), (0, 0, .17)], .052, 'glass', 14, False, bend=.13); cyl(.066, .03, -.17, 0, 0, 'brass', 18, 'x'); cyl(.066, .03, 0, 0, .14, 'brass', 18); tube([(-.14, .04, 0), (0, .04, 0), (0, .04, .14)], .012, 'brass_dark', 6, bend=.1)
        with lib_('pipe_T'): tube([(-.17, 0, 0), (.17, 0, 0)], .052, 'glass', 14, False); tube([(0, 0, 0), (0, 0, .17)], .05, 'glass', 14, False); [cyl(.066, .03, s*.17-(.03 if s > 0 else 0), 0, 0, 'brass', 18, 'x') for s in (-1, 1)]; cyl(.066, .03, 0, 0, .14, 'brass', 18); lathe([(0, -.05), (.04, -.04), (.055, 0), (.04, .04), (0, .05)], mat='brass', axis='y', n=20)
        with lib_('peg'): cyl(.022, .07, 0, -.05, 0, 'steel', 16, 'y'); cyl(.04, .015, 0, 0, 0, 'brass', 20, 'y')
        with lib_('capsule'): lathe([(0, -.11), (.03, -.108), (.045, -.09), (.045, -.06), (.038, -.055)], mat='brass', axis='x', n=24); lathe([(.038, -.055), (.038, .055)], mat='glass', axis='x', n=24); lathe([(.038, .055), (.045, .06), (.045, .09), (.03, .108), (0, .11)], mat='brass', axis='x', n=24); cyl(.02, .09, -.045, 0, 0, 'paper', 12, 'x')
        with lib_('wheel'): handwheel(.15, 'red_paint', 5)
        with lib_('nut'): lathe([(.016, 0), (.034, 0), (.034, .025), (.016, .025), (.016, 0)], mat='brass', n=6, smooth=False)
        with lib_('key'): ring(.022, .005, 0, 0, .05, 'brass', 24, 8); tube([(0, 0, .03), (0, 0, -.06)], .005, 'brass', 8); box(.02, .005, .012, .01, 0, -.058, 'brass', .001); box(.014, .005, .01, .007, 0, -.04, 'brass', .001)
        with lib_('keybit'): tube([(0, 0, .0), (0, 0, -.06)], .005, 'brass', 8); box(.02, .005, .012, .01, 0, -.058, 'brass', .001); box(.014, .005, .01, .007, 0, -.04, 'brass', .001)
        with lib_('keybow'): ring(.022, .005, 0, 0, 0, 'brass', 24, 8); cyl(.008, .02, 0, 0, -.04, 'brass', 10)
        with lib_('card'): box(.09, .004, .14, 0, 0, -.07, 'paper', .001)
        with lib_('halfkey'): box(.13, .004, .1, 0, 0, -.05, 'paper', .001)
        with lib_('fragment'): 
            lathe([(.05, -.006), (.075, -.008), (.08, 0), (.075, .008), (.05, .006), (.05, -.006)], mat='brass', axis='y', n=40); lathe([(0, -.012), (.03, -.012), (.048, 0), (.03, .012), (0, .012)], mat='crystal', axis='y', n=8, smooth=False)
        with lib_('medal'): lathe([(0, -.004), (.028, -.004), (.031, 0), (.028, .004), (0, .004)], mat='brass', axis='y', n=32); ring(.022, .002, 0, -.004, 0, 'brass_dark', 28, 6)
        with lib_('model'): prop('bronze_whale_statue', 0, 0, 0, 0, .15, 1500, col=False) if False else lathe([(0, -.1), (.02, -.09), (.035, -.03), (.035, .04), (.015, .1), (0, .11)], mat='copper', axis='x', n=20); box(.04, .02, .03, 0, 0, .03, 'brass', .005)
    # sichtbare Fundstücke in der Szene
    it = [('gear24', -12.75+.0, 2.2, .95, 'gear'), ]
def pickups():
    def it(name, x, y, z, rz=0, rx=0, ry=0): return part('it_'+name, x, y, z, rz, rx, ry)
    with it('gear24', -11.2, 2.15, .935, rx=90): gear(24, 'brass')
    with it('gear18a', -15.2, 3.7, 1.055, rx=90): gear(18, 'copper')
    with it('gear18b', -6.35, -.35, .012, rx=90): gear(18, 'copper')
    with it('gear30', -9.2, 3.35, .93, rx=90): gear(30, 'copper')
    with it('nut', 15.2, 4.05, .53): lathe([(.016, 0), (.034, 0), (.034, .025), (.016, .025), (.016, 0)], mat='brass', n=6, smooth=False)
    with it('keybit', -15.35, 4.75, 1.05, rz=30, rx=90): tube([(0, 0, .0), (0, 0, -.06)], .005, 'brass', 8); box(.02, .005, .012, .01, 0, -.058, 'brass', .001); box(.014, .005, .01, .007, 0, -.04, 'brass', .001)
    with it('keybow', 12.9, -4.98, 1.056, rx=90): ring(.022, .005, 0, 0, 0, 'brass', 24, 8); cyl(.008, .02, 0, 0, -.04, 'brass', 10)
    paper('karte_gaerten', .1, .16, -6.55, -12.2, .56*.85+.2, 30); paper('karte_konzert', .1, .16, -6.5, -9.5, .006, -40); paper('karte_observatorium', .1, .16, 6.7, 13.25, .7, 70)
    paper('brief_anton', .2, .28, 6.55, -11.95, .7, -25); paper('protokoll', .22, .3, 6.9, 1.0, 1.0, 0) if False else None
    with at(W-.1, 3.4-.0, 1.62, rz=-90): paper('protokoll', .26, .36, 0, -.012, 0, 0, lay=False)
    with at(-W+.1, -8.75, 1.7, rz=90): paper('aushang', .3, .42, 0, -.012, 0, 0, lay=False)
    with at(0, 3.35, 0): pass
    paper('dienstvorschrift', .22, .3, -4.95+.35, 13.05, .99+.0, 5) if False else None
    with at(3.6, 14.93, 1.7, rz=0): paper('dienstvorschrift', .3, .42, 0, -.012, -.9+.3, 0, lay=False)
    # Lage im Spiel von Plakette und Protokoll: src/levels/level1.ts build()
    with part('sec_whale', 0, -8.36, .24, rx=0): lathe([(0, -.012), (.05, -.01), (.06, 0)], mat='brass', axis='y', n=28)

def build():
    hall(); 
    with group('LM', 'hall'):
        with at(-W+.1, -8.0, 0, rz=90): ticket_machine()
        with at(W-.06, 1.05, 0, rz=-90): clocks()
        with at(-W, 1.05, 0, rz=90): board_big()
        with at(-4.6, 13.2, 0): signal_station()
        with at(0, 3.6, 0): console()
    furnish_hall(); rooms(); shaft()
    for nm, sx, y in (('west_s', -1, -4), ('west_n', -1, 6), ('east_s', 1, -4), ('east_n', 1, 6)):
        with at(sx*W, y, 0, rz=-90*sx): door(nm, nm); canvas('sign_'+nm, 1.3, .26, 0, -.09, 3.62)
        with at(sx*W, y, 0, rz=-90*sx), group('VC', 'hall'): box(1.4, .05, .34, 0, -.05, 3.45, 'brass', .012)
    dynamics(); items(); pickups()
    view('start', 'Schleuse', (0, -13.6, 1.65), (0, 0, 2.2)); view('mitte', 'Hallenmitte', (2.2, -4.4, 1.65), (0, 8, 2.6)); view('nord', 'Rosenfenster', (1.8, 9.8, 1.65), (0, 15, 3.6)); view('nische_sw', 'Leseecke West', (-4.9, -12.1, 1.6), (-7, -12.1, 1.0)); view('nische_so', 'Leseecke Ost', (4.9, -12.1, 1.6), (7, -12.1, 1.0)); view('nische_nw', 'Fensterplatz Nordwest', (-4.8, 11.3, 1.6), (-7, 13.2, 1.1)); view('nische_no', 'Fensterplatz Nordost', (4.2, 10.6, 1.6), (6.6, 13.2, .9))
    view('wal', 'Bronzewal', (0, -10.4, 1.6), (0, -7.2, 1.0)); view('r_west_s', 'Gepäckraum', (-9.4, -4, 1.65), (-14, -3.4, 1.0)); view('r_west_n', 'Uhrmacherwerkstatt', (-9.4, 6, 1.65), (-14, 4.6, 1.2)); view('r_east_s', 'Rohrpostamt', (9.4, -4, 1.65), (14, -4, 1.2)); view('r_east_n', 'Druckzentrale', (9.4, 6, 1.65), (14, 6, 1.2))
    view('bench', 'Werkbank', (-12.2, 3.6, 1.65), (-12.2, 1.6, 1.0)); view('gepaeck', 'Gepäckstücke', (-12.6, -3.9, 1.6), (-11.8, -2.2, .5)); view('regal', 'Schreibtisch im Gepäckraum', (-13.3, -5.6, 1.6), (-14.8, -5.6, .5)); view('schalter', 'Postschalter', (12.4, -6.5+.0, 1.65), (12.4, -4.9, 1.0)); view('plan', 'Tisch der Druckzentrale', (14.1, 4.4, 1.6), (15.4, 4.4, .4)); view('tafel', 'Anzeigetafel', (-2.6, 1.05, 1.7), (-8, 1.05, 4.6)); view('plakate', 'Reiseplakate', (-5.4, .6, 1.7), (-8, .6, 1.95)); view('kommode', 'Werkzeugkommode', (-13.9, 4.2, 1.6), (-15.4, 4.2, .95)); view('sofa', 'Ostseite der Halle', (4.6, -7.9, 1.65), (7.6, -7.9, .8))
if __name__ == '__main__':
    from pipeline import run
    SEA = (.22, .62, .85)
    amb = [(('AREA', (-3, 2, 13.5), 2100, SEA), dict(size=7, look=(0, 0, 0))), (('AREA', (0, 21, 8.5), 2300, (.30, .72, .9)), dict(size=6, look=(0, 2, 1)))]
    for sx in (-1, 1):
        for y in (-12.1, 13.1): amb.append((('AREA', (sx*10.5, y, 3.6), 420, SEA), dict(size=2.6, look=(sx*4, y, 1))))
        for y in (-6.6, -4, -1.4, 3.4, 6, 8.6): amb.append((('AREA', (sx*17.6, y, 2.7), 130, SEA), dict(size=1.3, look=(sx*12, y, .8))))
    for x, y, z, p in ((0, -16.6, 2.4, 60), (-7.2, -8.0, 2.7, 26), (0, 3.2, 2.6, 30), (-12.2, -4, 2.7, 34), (-12.2, 6, 2.7, 34), (12.2, -4, 2.7, 34), (12.2, 6, 2.7, 34)): amb.append((('POINT', (x, y, z), p, (1, .6, .28)), dict(r=.12)))
    pv = [((0, -13.8, 1.7), (0, 0, 2.6)), ((5.5, -1, 1.7), (-6, 4, 2.5)), ((-3, 9.8, 1.7), (4, -10, 2.4)), ((-9.3, -6.5, 1.7), (-14, -1, 1.1)), ((-9.2, 7.5, 1.7), (-14, 3, 1.3)), ((9.3, -6, 1.7), (14, -1, 1.4)), ((9.3, 4, 1.7), (13, 10, 1.4)), ((-4.8, -9.2, 1.7), (-8, -7.8, 1.4)), ((0, 1.6, 2.2), (0, 6, .8)), ((3.5, 11, 1.7), (-5, 14, 1.4))]
    run('level1', build, amb, (0, -1, 2.2), pv)
