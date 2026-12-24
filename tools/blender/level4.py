"""Level 4 – Das Observatorium der unmöglichen Spiegel: Kuppelhalle mit Galerie, Spiegelkabinett, Theas Zimmer und sein Spiegelbild."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import lib
S1 = lambda a: math.sin(math.radians(a)); C1 = lambda a: math.cos(math.radians(a)); GOLD = (1, .72, .40); COOL = (.55, .75, 1)
RH = 9.0; HW = 5.2; GZ = 2.8; GI = 6.1; EYE = (1.2, -4.1, 1.62); TC = (3.4, 2.6); KX = -12.2; KR = 3.3; ZY = 8.4
@contextmanager
def orts(b, r, z=0, cx=0, cy=0):
    """Punkt unter dem Winkel b (im Uhrzeigersinn ab Nord); lokal -Y zeigt zur Mitte."""
    with at(cx+S1(b)*r, cy+C1(b)*r, z, rz=-b): yield
@contextmanager
def gespiegelt(m):
    lib._frame.append(m)
    try: yield
    finally: lib._frame.pop()
def arc(r, a0, a1, n=12, cx=0, cy=0): return [(cx+S1(a0+(a1-a0)*k/n)*r, cy+C1(a0+(a1-a0)*k/n)*r) for k in range(n+1)]
def sektor(r0, r1, a0, a1, z, d, mat, n=24): plate(arc(r0, a0, a1, n)+arc(r1, a1, a0, n), (), d, mat, 'xy', y=z)
def bogen(prof, mat, a0, a1, n=24, cx=0, cy=0): lathe(prof, cx, cy, 0, mat, n, 'z', 90-a1, 90-a0)
def stern(r, x=0, y=0, z=0, mat='gold', zacken=5, d=.012, inn=.42, rx=0): 
    with at(x, y, z, rx=rx): plate([((r if q % 2 == 0 else r*inn)*S1(q*180/zacken), (r if q % 2 == 0 else r*inn)*C1(q*180/zacken)) for q in range(2*zacken)], (), d, mat, 'xz')
def scheibe(name, r, x=0, y=0, z=0, **k):
    """Runde Tafel cv_<name>, UV wie bei einem Quadrat der Kantenlänge 2r."""
    with part('cv_'+name, x, y, z, **k):
        bm = bmesh.new(); L = bm.loops.layers.uv.new('UVMap'); f = bm.faces.new([bm.verts.new((r*math.cos(2*pi*q/72), 0, r*math.sin(2*pi*q/72))) for q in range(72)])
        for l in f.loops: l[L].uv = (l.vert.co.x/r/2+.5, l.vert.co.z/r/2+.5)
        commit(bm, 'canvas', uv=None)
def walze(name):
    box(.34, .24, .1, 0, 0, 0, 'mahogany', .01); lathe([(.05, -.11), (.05, .11)], .0, 0, .16, 'black', 24, 'x'); lathe([(.052, -.02), (.052, .02)], 0, 0, .16, 'gold', 24, 'x'); [box(.02, .08, .14, sx*.13, 0, .08, 'brass', .004) for sx in (-1, 1)]
    tube([(.02, .0, .22), (.02, .06, .3), (.02, .1, .42)], .012, 'brass', 8); lathe([(.014, 0), (.03, .08), (.07, .18), (.14, .25), (.135, .25), (.06, .175)], .02, .1, .4, 'brass', 24)
def huelle():
    with group('LM', 'boden'):
        plate(circle(RH+.1, 96), [circle(2.1, 64), rect(-1.5, 5.3, 1.5, 8.3)], .14, 'marmorfliesen', 'xy', y=0)
        lathe([(2.12, -.02), (2.12, .003), (0, .003)][::1], 0, 0, 0, 'slate', 64)
        plate(rect(-1.9, -12.6, 1.9, -8.8), (), .14, 'marmorfliesen', 'xy', y=-.001); box(1.4, 5.0, .012, 0, -9.7, 0, 'velvet_teal', .004); [box(.05, 5.0, .016, sx*.66, -9.7, 0, 'gold', 0) for sx in (-1, 1)]
        plate(circle(KR+.05, 48, KX, 0), (), .14, 'checker', 'xy', y=.0); plate(rect(-9.2, -.95, -8.7, .95), (), .1, 'granite', 'xy', y=.004)
        # Lichtschacht
        for x, y, w, rz in ((-1.5, 6.8, 3.0, 90), (1.5, 6.8, 3.0, -90), (0, 5.3, 3.0, 180), (0, 8.3, 3.0, 0)):
            with at(x, y, -4.2, rz=rz): box(w, .1, 4.2, 0, .05, 0, 'stone', 0, 1)
        box(3.2, 3.2, .1, 0, 6.8, -4.3, 'stone', 0, 1)
        # Galerie
        sektor(GI, RH+.05, -75, 75, GZ, .2, 'parkett', 40); bogen([(GI-.02, GZ-.26), (GI-.06, GZ-.2), (GI-.06, GZ-.02), (GI-.01, GZ+.03), (GI+.14, GZ+.03)], 'mahogany', -75, 75, 48); 
        for b in (-75, 75): 
            with orts(b, 7.55, GZ-.24): box(.1, 2.95, .26, 0, 0, 0, 'mahogany', .01)
    with group('VC', 'boden'):
        for r in (2.1, 2.45): ring(r, 0, 0, 0, .004, 'gold', 72, axis='z', sq=(.045, .012))
        for k in range(16):
            with orts(k*22.5, 2.28): stern(.07, 0, 0, .012, rx=90) if False else lathe([(.05, .002), (.03, .012), (0, .014)], 0, 0, 0, 'gold', 10)
        for k in range(12): b = k*30+15; tube([(S1(b)*2.5, C1(b)*2.5, .002), (S1(b)*5.0, C1(b)*5.0, .002)], .012, 'gold', 4, False) if not (40 < b < 140 or b in (315, 345, 15)) else None
        for z in (-.7, -1.6, -2.5, -3.4):
            for a, b in (((-1.47, 5.33), (1.47, 5.33)), ((1.47, 5.33), (1.47, 8.27)), ((1.47, 8.27), (-1.47, 8.27)), ((-1.47, 8.27), (-1.47, 5.33))): tube([(*a, z), (*b, z)], .035, 'lamp_teal', 6)
        for sx in (-1, 1): box(.12, 3.2, .1, sx*1.56, 6.8, 0, 'brass', .02)
        box(3.2, .12, .1, 0, 5.24, 0, 'brass', .02)
        for sx in (-1, 1):
            for k in range(4): lathe([(.05, 0), (.03, .06), (.02, .5), (.03, .94), (.045, 1.0), (0, 1.04)], sx*1.62, 5.3+k*1.0, 0, 'brass', 12)
            for z in (.55, .98): tube([(sx*1.62, 5.3, z), (sx*1.62, 8.3, z)], .018, 'brass', 8)
            collider(.12, 3.1, 1.1, sx*1.62, 6.8, 0)
        # Geländer der Galerie, offen an der Treppe
        for a0, a1 in ((-75, 23.5), (43.5, 75)):
            n = max(3, round((a1-a0)/6)); P = arc(GI+.1, a0, a1, n)
            for x, y in P: lathe([(.04, 0), (.04, .04), (.02, .1), (.026, .5), (.018, .9), (.03, .96)], x, y, GZ, 'brass', 10)
            for z, r in ((GZ+.98, .032), (GZ+.5, .014)): tube([(x, y, z) for x, y in arc(GI+.1, a0, a1, n*2)], r, 'mahogany' if r > .02 else 'brass', 8)
            for k in range(n):
                b = a0+(a1-a0)*(k+.5)/n
                with orts(b, GI+.1, GZ+.73): ring(.15, .009, 0, 0, 0, 'gold', 20, 5); stern(.1, 0, 0, 0)
                with orts(b, GI+.1, GZ): collider((a1-a0)/n*pi/180*GI+.05, .1, 1.05)
        for b in (-75, 75):
            for z in (.5, .98): tube([(S1(b)*(GI+.1), C1(b)*(GI+.1), GZ+z), (S1(b)*RH, C1(b)*RH, GZ+z)], .02, 'brass', 8)
            with orts(b, 7.55, GZ): collider(.1, 2.9, 1.05)
        for b in (-62, -38, -19, 19, 44, 66):
            with orts(b, GI+.22): lathe([(.2, 0), (.2, .1), (.15, .16), (.16, .24), (.11, .3), (.1, 1.2), (.09, GZ-.62)], mat='granite', n=18); lathe([(.1, GZ-.62), (.13, GZ-.58), (.12, GZ-.5), (.2, GZ-.3), (.24, GZ-.24)], mat='gold', n=18); collider(.3, .3, 2.6)
    with group('LM', 'wand'):
        def wand(a0, a1, z0, z1, m='plaster_night'): bogen([(RH, z1), (RH, z0)], m, a0, a1, max(2, round((a1-a0)/4)))
        for a0, a1 in ((9.6, 44), (60, 170.4), (189.6, 264.2), (275.8, 350.4)): wand(a0, a1, 1.0, HW); bogen([(RH, 1.0), (RH-.08, 1.0), (RH-.08, .92), (RH-.04, .9), (RH-.04, .2), (RH-.09, .18), (RH-.09, 0)], 'mahogany', a0, a1, max(2, round((a1-a0)/4)))
        wand(44, 60, 0, 3.45); wand(44, 60, 4.95, HW); wand(170.4, 189.6, 3.2, HW); wand(264.2, 275.8, 2.6, HW); wand(350.4, 369.6, 2.6, HW)
        lathe([(RH-.02, HW+.3), (RH-.22, HW+.24), (RH-.25, HW+.1), (RH-.14, HW-.02), (RH-.12, HW-.16), (RH, HW-.22)], 0, 0, 0, 'marble', 96); 
        # Vorraum
        for sx in (-1, 1): 
            with at(sx*1.9, -10.8, 0, rz=-90*sx): box(3.7, .2, 3.2, 0, .1, 0, 'plaster_night', 0, 1); wainscot(-1.85, 1.85, 1.0)
        box(4.0, .2, 3.3, 0, -12.7, 0, 'plaster_night', 0, 1); box(4.2, 4.0, .2, 0, -10.8, 3.2, 'plaster_night', 0, 1)
        # Spiegelkabinett
        for a0, a1 in ((16.5, 73), (107, 343.5)): bogen([(KR, 3.2), (KR, .12)], 'damast_blau', a0, a1, 24, KX); bogen([(KR, .12), (KR-.05, .12), (KR-.05, 0)], 'granite', a0, a1, 24, KX)
        bogen([(KR, 3.2), (KR, 2.45)], 'damast_blau', -16.5, 16.5, 6, KX); bogen([(KR, 3.2), (KR, 2.6)], 'damast_blau', 73, 107, 6, KX); lathe([(0, 3.2), (KR+.02, 3.2)], KX, 0, 0, 'plaster_night', 40)
        for sx in (-1, 1): box(.5, .16, 2.6, -8.95, sx*1.0, 0, 'marble', .02); box(.36, .16, 2.45, KX+sx*1.02, 3.4, 0, 'marble', .02) 
        box(.56, 2.3, .2, -8.95, 0, 2.6, 'marble', .02); box(2.3, .4, .16, KX, 3.4, 2.4, 'marble', .02); box(2.0, .5, .1, KX, 3.42, -.1, 'granite', 0)
    with group('VC', 'wand'):
        for k in range(24): b = k*15+7.5; tube([(S1(b)*(RH-.02)*C1(t), C1(b)*(RH-.02)*C1(t), HW+.25+(RH-.4)*S1(t)) for t in range(0, 91, 9)], .055, 'brass', 6, False)
        for t in (22, 45, 66): ring((RH-.02)*C1(t), .05, 0, 0, HW+.25+(RH-.4)*S1(t), 'brass', 72, 6, 'z')
        lathe([(0, -.5), (.2, -.44), (.5, -.2), (.62, 0), (.5, .1)], 0, 0, HW+RH-.2, 'gold', 24)
        for b in (18, 32, 68, 84, 122, 142, 160, 200, 220, 240, 256, 284, 300, 320, 338):     # Pilaster und Leuchten
            with orts(b, RH):
                box(.26, .1, HW-.2, 0, -.05, 0, 'mahogany', .015); box(.34, .16, .16, 0, -.06, HW-.38, 'gold', .02); box(.05, .03, HW-1.7, 0, -.11, 1.2, 'gold', .005)
        for b in (25, 76, 112, 132, 151, 210, 230, 248, 292, 310, 329):
            with orts(b, RH): sconce(2.1) if not (-75 < ((b+180) % 360)-180 < 75) else None
        for b in (-62, -44, -14, 14, 32, 68):
            with orts(b, RH, GZ): sconce(1.55)
        rr = random.Random(5)       # Sternbilder aus Messing auf der Wand
        for b0 in (104, 126, 150, 208, 228, 250):
            P = [(rr.uniform(-1.2, 1.2), rr.uniform(3.0, 4.7)) for _ in range(6)]; P.sort()
            with orts(b0, RH-.02):
                Q = [(x, -.02+abs(x)**2/(2*RH)*-1, z) for x, z in P]
                for q in Q: stern(rr.uniform(.05, .1), q[0], q[1]-.02, q[2])
                tube(Q, .006, 'gold', 5)
        for b in (44, 60): 
            with orts(b, RH-.02, 3.4): box(.12, .2, 1.6, 0, 0, 0, 'brass', .02)
        for z in (3.42, 4.97): bogen([(RH+.05, z+.05), (RH-.12, z+.05), (RH-.12, z-.05), (RH+.05, z-.05)], 'brass', 44, 60, 8)
        for b in (49.3, 54.7):
            with orts(b, RH-.02, 3.4): box(.05, .1, 1.6, 0, 0, 0, 'brass', .01)
        with at(0, -8.95, 3.35, rz=180): pass
        for sx in (-1, 1): box(.3, .5, 3.2, sx*1.75, -8.9, 0, 'marble', .03); box(.36, .56, .12, sx*1.75, -8.9, 3.2, 'gold', .02)
        box(3.9, .5, .3, 0, -8.9, 3.3, 'marble', .03)
        with at(0, -9.18, 3.46): ornament_(1.8, .3)
        lathe([(0, 2.7), (.05, 2.72), (.11, 2.82), (.09, 2.95), (0, 3.0)], 0, -11, 0, 'bulb', 16); tube([(0, -11, 3.0), (0, -11, 3.2)], .015, 'brass', 6); lamp(0, -11, 2.6, 130, GOLD, .15, .9)
        for sx in (-1, 1): ring(.36, .03, sx*1.86, -10.8, 1.95, 'gold', 40, 8, 'x')
        ring(KR-.03, .04, KX, 0, 3.12, 'gold', 60, 8, 'z')
    with group('GLASS', 'dom'):
        lathe([((RH)*C1(t), HW+.25+(RH-.4)*S1(t)) for t in range(0, 91, 9)], 0, 0, 0, 'glass_sea', 48); bogen([(RH, 4.95), (RH, 3.45)], 'glass_sea', 44, 60, 8)
    for b in range(5, 360, 10):
        if abs(((b+180) % 360)-180) < 10 or 170 < b < 190 or 263 < b < 277: continue
        with orts(b, RH+.1): collider(1.7, .3, 5.4)
    for sx in (-1, 1): collider(.2, 3.8, 3.2, sx*2.0, -10.8, 0); collider(.5, .5, 3.2, sx*1.8, -8.9, 0); collider(.5, .16, 2.6, -8.95, sx*1.02, 0); collider(.5, .3, 2.5, KX+sx*1.12, 3.4, 0)
    collider(4, .2, 3.2, 0, -12.7, 0)
    for b in range(0, 360, 15):
        if b in (0, 90) or b in (345, 15) and False: continue
        if b in (75, 105): continue
        with orts(b, KR+.12, 0, KX): collider(.9 if b not in (15, 345) else .3, .2, 3.2)
def ornament_(w, h):
    for sg in (-1, 1): tube([(sg*w*.5*t, 0, h*.32*math.sin(t*pi*1.6)) for t in [k/12 for k in range(13)]], .012, 'gold', 6)
    stern(h*.45, 0, -.02, 0)
def torseite():
    """Verborgenes Tor im Norden, Spiegelwand davor, Brücke im Schacht."""
    with group('LM', 'tor'):
        for sx in (-1, 1): box(.3, .7, 2.6, sx*1.62, 9.1, 0, 'marble', .03)
        box(3.5, .7, .2, 0, 9.1, 2.4, 'marble', .02) if False else None
        box(3.0, 4.0, .1, 0, 11.2, -.1, 'stone', 0, 1); [box(.2, 4, 2.7, sx*1.6, 11.2, 0, 'stone', 0, 1) for sx in (-1, 1)]; box(3.2, 4, .2, 0, 11.2, 2.6, 'stone', 0, 1); box(3.2, .2, 2.7, 0, 13.2, 0, 'stone', 0, 1); box(3.0, .72, .1, 0, 8.66, -.1, 'marble', .01)
    with group('VC', 'tor'):
        for k in range(4): 
            y = 9.7+k*.9; ring(1.25, .04, 0, y, 1.25, 'lamp_teal', 48, 8)
    with part('spiegelwand', 0, 8.78, 0):
        plate(rect(-1.45, .02, 1.45, 2.56), [], .05, 'spiegel', y=0); plate(rect(-1.47, 0, 1.47, 2.58), [rect(-1.36, .12, 1.36, 2.46)], .06, 'gold', y=-.03)
        for x in (-.7, 0, .7): box(.03, .02, 2.4, x, -.012, .1, 'gold', .003)
    for sx, k in ((-1, 'l'), (1, 'r')):
        with part(f'tor_{k}', sx*1.42, 9.02, 0):
            g = -sx; box(1.4, .08, 2.5, g*.7, 0, .02, 'brass_dark', .02)
            for z, h in ((.2, .9), (1.3, 1.0)): plate(rect(g*.7-.52, z, g*.7+.52, z+h), [rect(g*.7-.45, z+.07, g*.7+.45, z+h-.07)], .025, 'gold', y=-.06)
            stern(.26, g*.7, -.055, 1.8, 'gold', 8); stern(.2, g*.7, -.055, .65, 'gold', 6)
    for k in range(6):      # hängt als Treppe im Schacht, hebt sich zur Brücke
        with part(f'bruecke_{k}', 0, 5.55+k*.5, 0):
            box(2.5, .47, .07, 0, 0, -.08, 'marble', .012); [box(.06, .48, .12, sx*1.25, 0, -.09, 'gold', .01) for sx in (-1, 1)]; box(2.4, .03, .012, 0, -.2, -.012, 'lamp_teal', 0)
    with part('gelaender', 0, 5.24, 0):
        for x in (-1.5, -.75, 0, .75, 1.5): lathe([(.05, 0), (.03, .06), (.02, .5), (.03, .94), (.045, 1.0), (0, 1.04)], x, 0, 0, 'brass', 12)
        for z in (.55, .98): tube([(-1.5, 0, z), (1.5, 0, z)], .018, 'brass', 8)
    with part('ausgang', 0, 10.4, 0): box(2.4, .1, .05, 0, 0, -.06, 'stone', 0)
    lamp(0, 11.2, 1.9, 90, (.5, .9, 1), .2, .3); lamp(0, 6.8, -2.6, 220, (.35, .85, 1), .4, 0); view('ausgang', 'Vor dem Lichtschacht', (0, 3.4, 1.65), (0, 8.8, 1.2))
def ringe():
    for n, r, rx, m in (('a', 6.3, 58, 'gold'), ('b', 5.6, -38, 'brass'), ('c', 4.9, 12, 'gold')):
        with part('ring_'+n, 0, 0, 9.3):
            with at(rx=rx):
                ring(r, 0, 0, 0, 0, m, 96, axis='z', sq=(.07, .2))
                for k in range(36): a = k*10; box(.02, .02, .08 if k % 3 else .14, S1(a)*(r-.04), C1(a)*(r-.04), -.05, 'brass_dark', 0)
                if n != 'b': lathe([(0, -.22), (.13, -.17), (.22, 0), (.13, .17), (0, .22)], r, 0, 0, 'copper' if n == 'a' else 'lamp_teal', 20)
def teleskop():
    with at(-3.6, 2.7, 0, rz=-28):
        with group('LM', 'teleskop'): lathe([(1.25, 0), (1.25, .14), (1.12, .18), (1.05, .5), (.9, .58), (0, .58)], mat='granite', n=40)
        with group('VC', 'teleskop'):
            ring(1.13, .025, 0, 0, .19, 'gold', 48, 6, 'z')
            for sx in (-1, 1):
                plate([(-.5, .5), (.5, .5), (.24, 2.6), (.1, 2.85), (-.1, 2.85), (-.24, 2.6)], [circle(.12, 16, 0, 1.1), circle(.1, 16, 0, 1.65)], .1, 'green_paint', 'xz') if False else None
                with at(sx*.78, 0, 0, rz=90): plate([(-.55, .55), (.55, .55), (.26, 2.5), (.14, 2.8), (-.14, 2.8), (-.26, 2.5)], [[(-.3, .75), (.3, .75), (.16, 1.9), (-.16, 1.9)]], .12, 'green_paint', y=-.06); lathe([(0, -.13), (.12, -.11), (.17, 0), (.17, .13)], 0, 0, 2.6, 'brass', 24, 'y')
            with at(.98, 0, 1.6): handrad_(.22)
            for k in range(3): 
                with at(-.92-.03*k, -.1+.25*k, 1.2+.2*k, rz=90): gear(20+6*k, 'brass', .014, .03)
        with part('teleskop', 0, 0, 2.6):
            with at(rx=-14):
                lathe([(.3, -2.0), (.34, -1.95), (.34, -1.4), (.46, -1.15), (.5, -1.1), (.5, 3.4), (.58, 3.5), (.62, 3.9), (.56, 3.95), (.52, 3.6), (0, 3.55)], mat='brass', n=40)
                for z in (-1.0, -.2, .9, 2.0, 3.1): ring(.52, .035, 0, 0, z, 'gold', 44, 8, 'z')
                lathe([(.2, -2.4), (.2, -2.0)], mat='black', n=28); lathe([(.09, -2.75), (.14, -2.72), (.14, -2.45), (.2, -2.4)], mat='brass_dark', n=24)
                cyl(.09, 2.2, .66, 0, -.9, 'brass_dark', 16); [box(.2, .05, .08, .58, 0, z, 'brass', .01) for z in (-.6, .9)]
                for sx in (-1, 1): cyl(.1, .3, sx*.5-(0 if sx > 0 else .3)+0, 0, 0, 'steel', 16, 'x')
        collider(2.0, 2.0, 2.6); 
        # Beobachterstuhl und Kiste
        with at(.1, -1.75, 0, rz=160): prop('ArmChair_01', 0, 0, 0, 0, .85, 3600)
        with part('it_okularglas', .1, -1.8, .52, rx=0): linsenglas()
        with part('sec_s4_kiste', 1.35, -1.35, 0, rz=24):
            box(.5, .36, .24, 0, 0, 0, 'woodfloor', .01); [box(.52, .02, .05, 0, sy*.18, z, 'darkwood', .003) for sy in (-1, 1) for z in (.03, .16)]; [box(.07, .17, .003, sx*.08, 0, .24, 'black', 0) for sx in (-1, 1)]
        view('nah_kiste', 'Beobachterplatz', (1.0, -3.3, 1.5), (.7, -1.4, .3)); lamp(.4, -1.6, 2.3, 46, GOLD, .1, .5); lathe([(0, 0), (.03, .02), (.045, .07), (.03, .12), (0, .13)], .4, -1.6, 2.2, 'bulb', 14)
        with group('VC', 'teleskop'): tube([(.4, -1.6, 2.34), (.4, -1.2, 2.5), (.5, -.6, 2.45)], .012, 'brass', 6)
def handrad_(r): 
    with at(rz=90): handwheel(r, 'red_paint', 5)
def linsenglas(): lathe([(0, .0), (.05, .004), (.085, .016), (.085, .022), (.05, .034), (0, .038)], mat='glas_farbe', n=36)
def fassung(): ring(.095, 0, 0, 0, .02, 'brass', 40, axis='z', sq=(.022, .045)); ring(.108, .006, 0, 0, .02, 'gold', 40, 6, 'z'); [cyl(.006, .02, .112*C1(a), .112*S1(a), .012, 'steel', 8) for a in (90, 210, 330)]
def komet(): 
    stern(.045, 0, 0, 0, 'silver', 6, .008); [tube([(.03, 0, .01+k*.004), (.08, 0, .03+.02*k), (.13+.01*k, 0, .035+.045*k+(.02 if k == 1 else 0))], .004, 'silver', 6) for k in (-1, 0, 1)]
def kartentisch():
    with at(-3.7, -3.9, 0, rz=0):
        with group('LM', 'stationen'): 
            box(2.3, 1.6, .1, 0, 0, .82, 'mahogany', .03); box(1.5, .9, .06, 0, 0, .14, 'mahogany', .02)
        with group('VC', 'stationen'):
            for sx in (-1, 1):
                for sy in (-1, 1): lathe([(.05, 0), (.07, .04), (.045, .1), (.05, .3), (.09, .42), (.05, .55), (.06, .82)], sx*.95, sy*.6, 0, 'mahogany', 16)
        with at(0, .16, 1.06, rx=-80): rahmen('o1', 1.95, 1.3, 0, 0, 0, 'gold', .05, .05)
        with at(0, -.72, 1.03, rx=-58): rahmen('o1_k', 1.95, .3, 0, 0, 0, 'brass', .03, .02)
        with at(-1.55, .25, 0):
            with group('VC', 'stationen'): standfuss(0, 0, 1.0, .035); box(.46, .56, .03, 0, 0, 1, 'mahogany', .01)
            dokument('sternkarte', 0, 0, 1.035, 6, True, .38, .5); collider(.45, .5, 1)
        view('o1', 'Sternbildertisch', (0, -1.3, 2.35), (0, -.32, .98)); collider(2.3, 1.6, .95); lamp(0, .3, 2.7, 60, GOLD, .12, .4)
        with group('VC', 'stationen'): tube([(1.05, .72, .92), (1.05, .72, 2.4), (.7, .5, 2.85), (0, .3, 2.85)], .018, 'brass', 8, bend=.2); lathe([(.03, .2), (.07, .16), (.2, .02), (.21, 0), (.19, .02), (.06, .13)], 0, .3, 2.68, 'green_paint', 24)
def schauglas():
    with at(EYE[0], EYE[1], 0, rz=-18.2):
        with group('VC', 'stationen'):
            standfuss(0, .85, 1.0, .06, 'brass_dark'); tube([(-.46, .85, 1.62), (-.46, .85, 1.12), (0, .85, 1.0), (.46, .85, 1.12), (.46, .85, 1.62)], .025, 'brass', 10, bend=.15); ring(.45, 0, 0, .85, 1.62, 'gold', 56, sq=(.05, .09)); ring(.41, .012, 0, .82, 1.62, 'brass_dark', 48, 6)
            for k in range(12): 
                with at(0, .8, 1.62, ry=k*30): box(.012, .01, .04, 0, 0, .43, 'black', 0)
        with at(0, .76, 1.15, rx=-31): rahmen('o3', .94, .27, 0, 0, 0, 'brass', .025, .018)
        with at(.95, .6, 0):
            with group('VC', 'stationen'): standfuss(0, 0, 1.0, .03); box(.34, .42, .03, 0, 0, 1, 'mahogany', .01)
            dokument('treppenplan', 0, 0, 1.035, -12, True, .28, .36); collider(.3, .3, 1)
        with part('o3_linse', 0, .85, 1.62): lathe([(0, -.012), (.2, -.01), (.4, 0), (.2, .01), (0, .012)], mat='glass', n=36, axis='y')
        collider(1.2, .3, 1.1, 0, .7, 0); view('o3', 'Schauglas', (0, 0, 1.62), (0, 3, .87)); anchor('o3_e', 0, 0, 1.62)
    anchor('o3_c', *TC, 0)
    with group('VC', 'stationen'):         # Drehteller mit Ziffern
        for r, m in ((2.75, 'gold'), (2.3, 'brass')): ring(r, 0, *TC, .006, m, 72, axis='z', sq=(.05, .014))
        for k in range(12):
            b = 180+k*30
            with at(TC[0]+S1(b)*2.52, TC[1]+C1(b)*2.52, .008, rz=-b+180):
                with at(rx=-90): text(str(k or 12), .2, 0, 0, 0, 'gold', .003)
        for k in range(16):
            b = k*22.5
            if 165 < b < 195: continue
            x, y = TC[0]+S1(b)*2.86, TC[1]+C1(b)*2.86
            if math.hypot(x, y) > GI-.1 or math.hypot(x, y) < 1.3: continue
            lathe([(.12, 0), (.11, .03), (.02, .06), (.016, .85), (.035, .9), (.03, .95), (0, .97)], x, y, 0, 'brass', 12)
    for i in range(6):
        with part(f'treppe_{i}', TC[0], .1+(i+.5)*.8333, (i+.5)*.4667):
            for k in range(3):
                y = (k-1)*.2778; z = (k-1)*.1556; box(1.5, .3, .06, 0, y, z+.0178, 'marble', .012); box(1.36, .03, .1, 0, y+.12, z-.08, 'marble', .004); box(1.5, .02, .02, 0, y-.15, z+.05, 'gold', .003)
                for sx in (-1, 1): lathe([(.018, 0), (.012, .1), (.02, .4), (.012, .78)], sx*.7, y, z+.07, 'brass', 8)
            for sx in (-1, 1): tube([(sx*.7, -.4167, .62), (sx*.7, .4167, .62+.4667)], .028, 'mahogany', 8); tube([(sx*.72, -.4167, -.33), (sx*.72, .4167, .137)], .045, 'gold', 8)
def mondlampe():
    with orts(101, RH-.12):
        with group('LM', 'stationen'): box(2.5, .62, .08, 0, -.36, .84, 'mahogany', .02); [box(.5, .5, .84, sx*.95, -.33, 0, 'mahogany', .015) for sx in (-1, 1)]; box(2.4, .05, 1.2, 0, -.05, .95, 'darkwood', .01)
        with group('VC', 'stationen'):
            for sx in (-1, 1): [box(.4, .02, .2, sx*.95, -.59, z, 'mahogany', .01) or lathe([(0, -.03), (.02, -.025), (.024, 0)], sx*.95, -.6, z+.1, 'brass', 12, 'y') for z in (.12, .36, .6)]
            ring(.56, 0, 0, -.12, 2.78, 'gold', 64, sq=(.07, .1)); [stern(.05, S1(a)*.7, -.1, 2.78+C1(a)*.7) for a in range(0, 360, 30)]
        rahmen('o4', 1.9, 1.0, 0, -.1, 1.55, 'gold', .04, .04); scheibe('o4_m', .53, 0, -.13, 2.78)
        with part('mond', 0, -1.3, 4.3): lathe([(.62*S1(t), -.62*C1(t)) for t in range(0, 181, 9)], mat='ivory', n=36)
        with part('doc_mondkalender', -1.55, -.1, 1.7): quad(.5, .62, mat='canvas_paper')
        with group('VC', 'stationen'): 
            with at(-1.55, -.09, 1.7): plate(rect(-.29, -.35, .29, .35), [rect(-.25, -.31, .25, .31)], .03, 'gold', y=-.02)
        prop('mantel_clock_01', 1.0, -.38, .92, 0, 1, 2500, False); prop('vintage_oil_lamp', -1.0, -.4, .92, 0, 1, 2500, False); prop('moon_rock_01', .55, -.45, .92, 30, .35, 1200, False)
        collider(2.5, .7, 1); view('o4', 'Mondlampe', (0, -2.35, 1.9), (0, 0, 1.95)); lamp(0, -1.1, 2.6, 60, (1, .86, .62), .1, .4)
def kabinett():
    with at(KX, 0, 0):
        with group('VC', 'kabinett'):
            lathe([(.42, 0), (.42, .08), (.3, .14), (.24, .2), (.22, .8), (.32, .92), (.36, .95), (.36, 1.0), (0, 1.0)], mat='marble', n=32); ring(.33, .015, 0, 0, .96, 'gold', 36, 6, 'z')
            for k in range(3): lathe([(0, 0), (.05, .02), (.07, .1), (.05, .18), (0, .2)], .5*S1(k*120), .5*C1(k*120), 2.75, 'bulb', 12)
            ring(.5, .02, 0, 0, 2.98, 'gold', 40, 8, 'z'); [tube([(.5*S1(k*120), .5*C1(k*120), 2.95), (0, 0, 3.2)], .012, 'brass', 6) for k in range(3)]
        lamp(0, 0, 2.6, 150, GOLD, .2, .8)
        with at(.05, 0, 1.36, rz=90): rahmen('o2_f', .62, .62, 0, 0, 0, 'gold', .04, .03); schild('o2_s', .8, .13, 0, -.33, -.56)
        for i in range(6):
            b = [205, 231, 257, 283, 309, 335][i]
            with orts(b, KR-.1):
                with group('VC', 'kabinett'):
                    A = [(-.56, .25), (.56, .25), (.56, 1.95)]+[(.56*C1(t), 1.95+.5*S1(t)) for t in range(10, 180, 10)]+[(-.56, 1.95)]; plate([(x*1.12, .16+(z-.16)*1.04 if z > 1 else .16) for x, z in A], [A], .08, 'gold', y=-.06); plate(A, (), .02, 'spiegel', y=.0)
                    stern(.09, 0, -.09, 2.56); lathe([(.05, 0), (.04, .1), (.06, .16)], -.5, -.02, 0, 'gold', 10); lathe([(.05, 0), (.04, .1), (.06, .16)], .5, -.02, 0, 'gold', 10)
                canvas(f'o2_{i}', .94, .94, 0, -.03, 1.36); schild(f'o2_n{i}', .2, .13, 0, -.08, .5)
        with orts(38, KR-.06):
            with part('sec_s4_blind', 0, 0, .25): plate(rect(-.24, 0, .24, 1.75), [], .03, 'black', y=0); plate(rect(-.28, -.04, .28, 1.79), [rect(-.22, .02, .22, 1.73)], .05, 'gold', y=-.02)
        with orts(58, KR-.02):
            with group('VC', 'kabinett'): box(.5, .24, .03, 0, -.12, 1.05, 'marble', .008); [tube([(sx*.18, -.02, .85), (sx*.18, -.2, 1.05)], .012, 'gold', 6) for sx in (-1, 1)]
            with part('it_fassung', .06, -.13, 1.085): fassung()
        with orts(125, KR-.03):
            with part('doc_spiegelregeln', 0, -.02, 1.6): quad(.42, .52, mat='canvas_paper')
            with group('VC', 'kabinett'): plate(rect(-.25, 1.3, .25, 1.9), [rect(-.21, 1.34, .21, 1.86)], .03, 'gold', y=-.03)
        with orts(152, KR-.38):
            prop('side_table_01', 0, 0, 0, 0, .9); z = ph('side_table_01')[1].z*.9
            with part('doc_ton_jonas4', 0, 0, z): walze('')
        prop('Ottoman_01', 2.0, -1.55, 0, 30, .7, 2500); view('o2', 'Spiegelkabinett', (2.75, 0, 1.7), (-.5, 0, 1.42)); view('kabinett', 'Im Spiegelkabinett', (1.7, 1.6, 1.65), (-2, -1, 1.4)); view('nah_blind', 'Schmaler Spiegel', (.9, .8, 1.6), (2.05, 2.6, 1.1)); collider(.8, .8, 1.6)
    with at(KX, 3.42, 0):
        for k, sx in (('l', -1), ('r', 1)):
            with part(f'door_zimmer_{k}', sx*.88, 0, .02):
                g = -sx; box(.87, .07, 2.36, g*.44, 0, 0, 'mahogany', .012)
                for z, h in ((.15, .8), (1.1, 1.1)): [plate(rect(g*.44-.32, z, g*.44+.32, z+h), [rect(g*.44-.27, z+.05, g*.44+.27, z+h-.05)], .02, 'gold', y=y) for y in (-.05, .03)]
                lathe([(0, -.075), (.025, -.07), (.028, -.03)], g*.8, 0, 1.05, 'brass', 14, 'y')
        anchor('door_zimmer', 0, 0, 0)
# ---------------------------------------------------------------- Theas Zimmer, doppelt gebaut
def raum(echt):
    Z = 'zimmer' if echt else 'spiegelzimmer'
    with group('LM', Z):
        box(5.8, 4.9, .1, 0, -2.42, -.1, 'woodfloor', 0, 1); box(5.9, 5.0, .1, 0, -2.42, 3.0, 'plaster', 0, 1); box(3.2, 2.4, .014, 0, -1.9, 0, 'damast_blau', .004)
        for sx in (-1, 1):
            with at(sx*2.9, -2.4, 0, rz=-90*sx): box(4.9, .12, 3.0, 0, .06, 0, 'plaster_teal', 0, 1); wainscot(-2.42, 2.42, .95)
        with at(0, -4.84, 0, rz=180):
            for a, b in ((-2.9, -.98), (.98, 2.9)): box(b-a, .12, 3.0, (a+b)/2, .06, 0, 'plaster_teal', 0, 1); wainscot(a, b, .95)
            box(1.96, .12, .6, 0, .06, 2.4, 'plaster_teal', 0, 1)
    with group('VC', Z):
        ring(1.05, 0, 0, -1.9, .012, 'gold', 48, axis='z', sq=(.03, .006)); box(5.6, .05, .06, 0, -4.8, 2.9, 'gold', .01)
        # Regal Westwand
        with at(-2.88, -1.75, 0, rz=90):
            for z in (1.1, 1.62): box(2.6, .3, .04, 0, -.17, z, 'mahogany', .008)
            for x in (-1.25, 0, 1.25): box(.04, .28, .5, x, -.16, 1.12, 'mahogany', .006); tube([(x, -.02, .92), (x, -.26, 1.1)], .012, 'brass', 6)
            for k in range(9): box(.05+.004*(k % 3), .19, .24+.02*(k % 4), -.95+k*.065, -.15, 1.14, ('leather', 'velvet_teal', 'darkwood', 'red_paint')[k % 4], .004)
        # Schreibtisch Ostwand
        with at(2.45, -1.75, 0, rz=-90):
            box(1.7, .8, .05, 0, 0, .74, 'mahogany', .012); [box(.42, .7, .72, sx*.6, 0, .02, 'mahogany', .012) for sx in (-1, 1)]; box(1.0, .6, .008, 0, -.05, .79, 'velvet_teal', .002)
            for z in (.08, .3): [box(.36, .02, .18, sx*.6, -.355, z, 'mahogany', .008) or lathe([(0, -.03), (.018, -.025), (.02, 0)], sx*.6, -.365, z+.09, 'brass', 12, 'y') for sx in (-1, 1)]
            lathe([(0, 0), (.05, .003), (.055, .08), (.05, .085)], .25, .2, .8, 'brass', 14); [tube([(.25+.02*C1(a), .2+.02*S1(a), .82), (.25+.05*C1(a), .2+.05*S1(a), .98)], .004, 'red_paint', 5) for a in (0, 130, 250)]
        with at(0, -4.72, 2.62, rz=180): box(1.1, .03, .3, 0, .03, -.15, 'gold', .008)
        with at(-2.2, -4.3, 0): lathe([(.16, 0), (.17, .2), (.15, .42), (.17, .46)], mat='brass', n=18); [box(.02, .02, .6, .05*S1(a), .05*C1(a), .2, 'darkwood', 0) for a in (0, 120, 240)]
        with at(2.2, -4.2, 0): fern(0, 0, .4, .9, 12, 'leaf2'); topf(0, 0, 0, .2, .4, 'copper')
        lathe([(0, 2.5), (.08, 2.52), (.16, 2.64), (.13, 2.78), (0, 2.82)], 0, -2.3, 0, 'bulb', 18); tube([(0, -2.3, 2.82), (0, -2.3, 3.0)], .014, 'brass', 6)
    if echt:
        lamp(0, -2.3, 2.4, 190, GOLD, .16, .8)
        for sx in (-1, 1): collider(.2, 5, 3, sx*3.0, -2.4, 0)
        collider(1.9, .2, 3, -1.95, -4.92, 0); collider(1.9, .2, 3, 1.95, -4.92, 0); collider(.85, 1.75, .8, 2.45, -1.75, 0); collider(.35, 2.6, 1.8, -2.75, -1.75, 0); collider(5.8, .2, 3, 0, .05, 0); collider(.4, .4, .9, 2.2, -4.2, 0); collider(.35, .35, .5, -2.2, -4.3, 0)
    else:
        lamp(0, -2.3, 2.4, 190, GOLD, .16, .8)
        with group('VC', Z), at(0, -4.84, 0, rz=180):       # Spiegelbild der Tür
            for sx in (-1, 1):
                box(.87, .07, 2.36, sx*.44, .04, .02, 'mahogany', .012); box(.16, .18, 2.45, sx*.98, 0, 0, 'marble', .02); lathe([(0, -.045), (.025, -.04), (.028, 0)], sx*.09, 0, 1.05, 'brass', 14, 'y')
                for z, h in ((.17, .8), (1.12, 1.1)): plate(rect(sx*.44-.32, z, sx*.44+.32, z+h), [rect(sx*.44-.27, z+.05, sx*.44+.27, z+h-.05)], .02, 'gold', y=-.01)
            box(2.3, .2, .16, 0, 0, 2.4, 'marble', .02)
def ding(i, falsch):
    """Gegenstand i im Zimmer-Bezug (Glas bei y=0, Zimmer in -Y); falsch = die Abweichung im Spiegelzimmer."""
    if i == 0:
        with at(-2.86, -1.75, 2.28, rz=90):
            lathe([(0, -.05), (.27, -.05), (.3, -.03), (.3, 0)], mat='gold', n=40, axis='y'); lathe([(0, -.056), (.25, -.056)], mat='ivory', n=40, axis='y')
            for k in range(12): 
                with at(0, -.06, 0, ry=k*30): box(.012, .006, .04, 0, 0, .19, 'black', 0)
            for a, l, w in ((240 if falsch else 120, .13, .022), (0, .2, .014)):
                with at(0, -.066, 0, ry=a): box(w, .006, l, 0, 0, -.02, 'black', 0)
    if i == 1:
        with at(-2.7, -.72 if falsch else -2.75, 1.64): lathe([(.1, 0), (.09, .02), (.02, .05), (.015, .1)], mat='brass', n=20); lathe([(.15*S1(t), .26-.15*C1(t)) for t in range(0, 181, 12)], mat='blue_paint', n=28); ring(.17, .008, 0, 0, .26, 'gold', 36, 6, 'y'); [fels(.1*S1(a), .1*C1(a), .26+.05*C1(a*2), .06, .06, .05, 'moss', a, 1) for a in (20, 140, 250)]
    if i == 2:
        with at(-2.7, -1.75, 1.64, rz=90):
            n = 4 if falsch else 5
            for k in range(n): box(.055, .19, .26+.02*(k % 2), -.2+k*.075, 0, 0, ('red_paint', 'ivory', 'red_paint', 'ivory', 'red_paint')[k], .005)
            if falsch: box(.26, .19, .055, .26, 0, 0, 'red_paint', .005)
    if i == 3: prop('ArmChair_01', -1.35, -1.75, .014, 0 if falsch else 180, .95, 3600, False)
    if i == 4:
        with at(2.4, -1.15, .79): lathe([(.09, 0), (.08, .02), (.02, .04), (.014, .3), (.03, .34)], mat='brass', n=20); lathe([(.06, .5), (.16, .32), (.155, .32), (.055, .5)], mat='green_paint', n=28); lathe([(0, .33), (.04, .35), (.05, .4), (.03, .45), (0, .46)], mat='black' if falsch else 'bulb', n=14)
    if i == 6:
        with at(2.5, -2.4, .79):
            lathe([(.05, 0), (.075, .05), (.08, .12), (.04, .2), (.05, .24), (.045, .24), (.03, .2)], mat='porcelain', n=24)
            for k in range(2 if falsch else 3): a = k*120; tube([(0, 0, .16), (.05*C1(a), .05*S1(a), .34), (.1*C1(a), .1*S1(a), .44)], .005, 'leaf', 5); bluete(.1*C1(a), .1*S1(a), .44, 'pet_orange', .08, 9)
    if i == 7:
        with at(1.05, -1.0, 0, rz=180 if falsch else 0):
            for a in (30, 150, 270): tube([(0, 0, 1.15), (.32*C1(a), .32*S1(a), 0)], .018, 'mahogany', 8)
            lathe([(.05, 1.1), (.06, 1.18), (0, 1.2)], mat='brass', n=14)
            with at(0, 0, 1.25, rx=-65): lathe([(0, -.4), (.03, -.4), (.03, -.2), (.045, -.18), (.045, .3), (.06, .34), (.06, .5), (.05, .5), (0, .44)], mat='brass', n=20); ring(.05, .008, 0, 0, 0, 'gold', 20, 6, 'z')
def zimmer():
    B = Matrix.Translation((KX, ZY, 0)); Sp = B @ Matrix.Diagonal((1, -1, 1, 1))
    with at(KX, ZY, 0):
        raum(True)
        for i in (0, 1, 2, 3, 4, 6, 7):
            with group('VC', 'zimmer'): ding(i, False)
        canvas('o5_s', .98, .2, 0, -4.73, 2.62, rz=180); collider(.8, .8, .9, -1.35, -1.75, 0); collider(.4, .4, 1.2, 1.05, -1.0, 0)
        with group('LM', 'zimmer'): plate(rect(-2.95, 0, 2.95, 3.0), [rect(-2.45, .35, 2.45, 2.6)], .12, 'plaster_teal', y=-.06)
        with group('VC', 'zimmer'):
            plate(rect(-2.62, .2, 2.62, 2.76), [rect(-2.45, .35, 2.45, 2.6)], .2, 'gold', y=-.12)
            for sx in (-1, 1):
                for z in (.28, 2.68): stern(.09, sx*2.53, -.14, z, 'brass', 8)
            with at(0, -.14, 2.72): ornament_(1.6, .4)
        with group('GLASS', 'zimmer'): plate(rect(-2.45, .35, 2.45, 2.6), (), 0, 'glass_sea', y=0)
        with at(0, -.2, .3, rx=-30): rahmen('o5_p', .9, .2, 0, 0, 0, 'brass', .03, .02)
        with part('doc_zimmerzettel', 1.05, -.135, .52 if False else 1.0): quad(.01, .01, mat='canvas_paper') if False else quad(.24, .3, mat='canvas_paper')
        with at(2.45, -1.75, 0, rz=-90):
            with part('sec_s4_schublade', 0, -.34, .62): box(.6, .03, .1, 0, 0, 0, 'mahogany', .008); lathe([(0, -.035), (.018, -.03), (.02, 0)], 0, -.01, .05, 'gold', 12, 'y'); box(.54, .3, .06, 0, .17, .01, 'woodfloor', .003)
            with part('doc_foto_teleskop', -.18, -.08, .805, rz=14): quad(.26, .19, rx=-90, mat='canvas_paper')
            with part('doc_foto_zimmer', .32, -.14, .806, rz=-20): quad(.26, .19, rx=-90, mat='canvas_paper')
        view('o5', 'Das umgekehrte Zimmer', (0, -3.7, 1.72), (0, 0, 1.42)); view('zimmer', 'Theas Zimmer', (.3, -.6, 1.65), (0, -4.8, 1.4)); view('nah_schreibtisch', 'Schreibtisch', (1.2, -1.9, 1.6), (2.4, -1.75, .75)); view('nah_regal', 'Regal', (-1.2, -1.6, 1.7), (-2.8, -1.75, 1.6))
    with gespiegelt(Sp): raum(False)
    for i in (0, 1, 2, 3, 4, 6, 7):
        for f in (False, True):
            with part(f'o5_{"f" if f else "r"}{i}'):
                with gespiegelt(Sp): ding(i, f)
    canvas('o5_t', .98, .2, KX, ZY+4.73, 2.62)
def galerie():
    with orts(-28, 7.8, GZ):       # Planetenmaschine
        with group('VC', 'galerie'):
            lathe([(.62, 0), (.62, .06), (.5, .1), (.2, .16), (.14, .3), (.14, .6), (.5, .78), (.56, .84), (.56, .9), (0, .9)], mat='mahogany', n=36); ring(.55, .02, 0, 0, .9, 'gold', 48, 6, 'z')
            lathe([(.05, .9), (.05, 1.1), (.03, 1.12), (.03, 1.42)], mat='brass', n=16); lathe([(.17*S1(t), 1.55-.17*C1(t)) for t in range(0, 181, 12)], mat='bulb', n=28)
            for i in range(4): ring(.3+.14*i, .007, 0, 0, 1.0+.0*i, 'brass', 72, 5, 'z')
            for k in range(8): a = k*45; tube([(.24*S1(a), .24*C1(a), 1.0), (.74*S1(a), .74*C1(a), 1.0)], .004, 'brass', 4, False)
            for k in range(4): a = k*90+45; tube([(.5*S1(a), .5*C1(a), .85), (.72*S1(a), .72*C1(a), 1.0)], .012, 'brass', 6)
            box(.04, .56, .012, 0, -.5, 1.005, 'gold', .003); plate([(-.06, -.78), (.06, -.78), (0, -.68)], (), .02, 'gold', 'xy', y=1.02)
        for i, (m, r) in enumerate((('silver', .045), ('pet_gelb', .06), ('copper', .05), ('ivory', .08))):
            with part(f'o6_p{i}', 0, 0, 1.12+.05*i): L_ = .3+.14*i; tube([(0, 0, 0), (0, -L_, 0)], .008, 'brass', 6); lathe([(.035, -.015), (.035, .015)], mat='gold', n=16); lathe([(r*S1(t), -r*C1(t)) for t in range(0, 181, 15)], 0, -L_, 0, m, 22); ring(r*1.5, .006, 0, -L_, 0, 'gold', 28, 5, 'z') if i == 3 else None
        with at(0, -1.12, .84, rx=-48): rahmen('o6', 1.6, .5, 0, 0, 0, 'brass', .03, .025)
        with group('VC', 'galerie'): [standfuss(sx*.6, -1.06, .78, .025) for sx in (-1, 1)]
        collider(1.3, 1.6, 1.0, 0, -.2, 0); view('o6', 'Planetenmaschine', (0, -1.8, 2.15), (0, -.82, .92), GZ); lamp(0, 0, 1.75, 50, GOLD, .15, .5)
        with at(1.25, -.2, 0):
            with group('VC', 'galerie'): standfuss(0, 0, 1.0, .03); box(.34, .42, .03, 0, 0, 1, 'mahogany', .01)
            dokument('planetenheft', 0, 0, 1.035, -20, True, .25, .33); collider(.3, .3, 1)
    with orts(52, 7.75, GZ):       # Karte ohne Norden
        with group('VC', 'galerie'):
            lathe([(.5, 0), (.5, .05), (.4, .1), (.12, .2), (.1, .6), (.3, .76), (.9, .8), (.95, .84), (.93, .88), (0, .88)], mat='mahogany', n=48); ring(.9, .02, 0, 0, .89, 'gold', 60, 6, 'z')
        scheibe('o7', .89, 0, 0, .895, rx=-90)
        with at(0, -1.0, .8, rx=-48): rahmen('o7_k', 1.5, .24, 0, 0, 0, 'brass', .03, .02)
        with group('VC', 'galerie'): [standfuss(sx*.6, -.98, .72, .025) for sx in (-1, 1)]
        with at(-1.3, .1, 0):
            with group('VC', 'galerie'): standfuss(0, 0, 1.0, .03); box(.34, .42, .03, 0, 0, 1, 'mahogany', .01)
            dokument('fensterblick', 0, 0, 1.035, 15, True, .25, .33); collider(.3, .3, 1)
        collider(1.6, 1.8, .95, 0, -.1, 0); view('o7', 'Karte ohne Norden', (0, -1.55, 2.25), (0, -.36, .85), GZ); lamp(0, -.2, 2.1, 46, GOLD, .12, .4)
    with orts(-60, 8.4, GZ): prop('Sofa_01', 0, 0, 0, 0, .8)
    with orts(-72, 8.4, GZ): prop('round_wooden_table_01', .6, -.3, 0, 0, .55, 2500) if False else None
    with orts(5, 8.62, GZ): prop('wooden_bookshelf_worn', 0, 0, 0, 0, .95, 3000)
    with orts(16, 8.6, GZ): prop('potted_plant_01', 0, 0, 0, 0, .8, 4000, False)
    with orts(70, 8.4, GZ): prop('antique_ceramic_vase_01', 0, 0, 0, 0, 1, 2500, False)
    with orts(-46, 8.6, GZ): prop('vintage_cabinet_01', 0, 0, 0, 0, .7, 3000) if False else prop('bronze_ray_statue', 0, 0, 0, 0, .9, 3000, False)
    view('galerie', 'Galerie', (2.6, 6.2, GZ+1.65), (-3, 6.6, GZ+1), GZ); view('fenster', 'Galeriefenster', (4.6, 5.0, GZ+1.65), (7.2, 5.6, GZ+1.3), GZ)
def drehwerk():
    with group('LM', 'stationen'): lathe([(1.12, 0), (1.12, .1), (1.0, .16), (.62, .24), (.5, .36), (.5, .6), (.8, .8), (1.14, .88), (1.16, .94), (0, .94)], mat='granite', n=48)
    with group('VC', 'stationen'):
        ring(1.12, .03, 0, 0, .94, 'gold', 72, 8, 'z'); ring(1.02, .018, 0, 0, .14, 'gold', 60, 6, 'z')
        for k in range(8): 
            with orts(k*45, .52, .46): stern(.1, 0, .0, 0) if False else None
    scheibe('o8', 1.09, 0, 0, .95, rx=-90)
    with at(0, -1.38, .82, rx=-46): rahmen('o8_k', 1.9, .42, 0, 0, 0, 'gold', .04, .025)
    with group('VC', 'stationen'): [standfuss(sx*.8, -1.32, .66, .03) for sx in (-1, 1)]
    view('o8', 'Drehwerk des Hauses', (0, -2.05, 2.75), (0, -.62, .9)); collider(1.9, 2.0, 1, 0, 0, 0); collider(1.9, .3, .8, 0, -1.33, 0); lamp(0, 0, 3.9, 200, GOLD, .25, 0)
def ausstattung():
    # Vorraum
    with at(1.45, -10.9, 0, rz=-90): prop('side_table_01', 0, 0, 0, 0, 1); z = ph('side_table_01')[1].z; dokument('thea_brief', 0, 0, z+.004, 10, True, .24, .32)
    prop('potted_plant_04', -1.45, -9.7, 0, 0, .8, 4500, False); box_col(-1.45, -9.7, .35, .35, 1); prop('horse_statue_01', -1.5, -11.9, 0, 40, 1, 2500, False) if False else None
    # Halle
    for b, m, s, rz in ((70, 'wooden_bookshelf_worn', .9, 0), (30, 'wooden_bookshelf_worn', .9, 0), (-33, 'wooden_bookshelf_worn', .9, 0), (-52, 'wooden_bookshelf_worn', .9, 0), (142, 'vintage_grandfather_clock_01', 1, 0), (205, 'GothicCommode_01', .9, 0), (240, 'vintage_wooden_drawer_01', 1, 0)):
        with orts(b, RH-.36): prop(m, 0, 0, 0, rz, s, 4500)
    with orts(205, RH-.4): prop('bronze_whale_statue', 0, 0, ph('GothicCommode_01')[1].z*.9, 0, .9, 3500, False)
    with orts(130, 7.9): prop('standing_chalkboard_01', 0, 0, 0, 12, 1, 3000)
    with orts(158, 7.7): prop('ArmChair_01', 0, 0, 0, 20, .95, 3600); 
    with orts(226, 7.7): prop('ArmChair_01', 0, 0, 0, -30, .95, 3600)
    with orts(215, 7.2): 
        prop('side_table_01', 0, 0, 0, 0, .95); z = ph('side_table_01')[1].z*.95
        with part('doc_ton_thea', 0, 0, z): walze('')
    with orts(240, RH-.4): prop('vintage_microscope', -.2, -.02, ph('vintage_wooden_drawer_01')[1].z, 20, 1, 3000, False); prop('binoculars', .25, -.05, ph('vintage_wooden_drawer_01')[1].z, 50, 1, 2000, False)
    with orts(122, RH-.5): prop('wooden_ladder', .6, .2, 0, 0, .8, 2000, False) if False else None
    for b, r, m, s in ((168, 7.6, 'potted_plant_02', .8), (196, 7.8, 'potted_plant_02', .8), (84, 7.9, 'potted_plant_01', .8), (252, 7.9, 'potted_plant_01', .8)):
        with orts(b, r): prop(m, 0, 0, 0, b, s, 4500, False); box_col(0, 0, .35, .35, 1)
    # Armillarsphäre
    with orts(116, 7.3): 
        with group('VC', 'halle'):
            lathe([(.34, 0), (.34, .06), (.12, .12), (.07, .3), (.06, .7), (.1, .78)], mat='mahogany', n=24)
            for rx, r in ((0, .42), (60, .4), (-50, .38), (90, .36)):
                with at(0, 0, 1.22, rx=rx, rz=rx): ring(r, 0, mat='gold', n=48, axis='z', sq=(.02, .035))
            lathe([(.1*S1(t), 1.22-.1*C1(t)) for t in range(0, 181, 15)], mat='blue_paint', n=20); tube([(0, 0, .78), (0, 0, 1.64)], .008, 'steel', 6)
        collider(.7, .7, 1.6)
    for i, (m, x, y, z, s) in enumerate((('book_encyclopedia_set_01', 1.45, 2.95, .94, .01), ('vintage_suitcase', -1.4, -12.1, .02, .8), ('wooden_stool_01', -5.2, -4.9, .02, .85), ('wicker_basket_01', 6.6, -4.6, .02, .7), ('seadogs_compass', -2.75, -3.35, .95, 1), ('throw_pillows_01', -5.7, 6.1, 2.82, .7), ('wooden_crate_02', -6.6, 1.3, .02, .7))):
        if m != 'book_encyclopedia_set_01': prop(m, x, y, z, i*37, s, 1500, False, name=f'dyn_{m}_{i}')
    for x, y, z, p in ((-5.5, -5.5, 4.2, 150), (5.5, -5.5, 4.2, 150), (-6.5, 1.5, 4.4, 120), (0, 5.2, 6.4, 260), (6.6, 1.2, 4.0, 90), (4.6, 6.6, 1.9, 40), (-4.8, 6.4, 1.9, 40)): lib.lights.append((Vector((x, y, z)), p, (1, .80, .56), .3))
def teile():
    with at(0, 0, -60):
        x = [0]
        def L_(n): x[0] += 3; return part('lib_'+n, x[0], 0, 0)
        with L_('linsenglas'):
            with at(rx=60): linsenglas()
        with L_('fassung'):
            with at(rx=60): fassung()
        with L_('okular'):
            with at(rx=60): linsenglas(); fassung()
        with L_('komet'): komet()
def build():
    R.seed(41); huelle(); torseite(); ringe(); teleskop(); kartentisch(); schauglas(); mondlampe(); kabinett(); zimmer(); galerie(); drehwerk(); ausstattung(); teile()
    view('start', 'Vorraum', (0, -11.4, 1.65), (0, 0, 2.6)); view('mitte', 'Kuppelhalle', (.4, -6.6, 1.65), (0, 4, 3.6)); view('west', 'Westseite', (-5.6, -.6, 1.65), (-9, 0, 1.6)); view('ost', 'Ostseite', (5.4, -3.2, 1.65), (8.6, -1.4, 1.8)); view('nord', 'Unter der Galerie', (-2.2, 4.9, 1.65), (.5, 8, 1.3)); view('treppe', 'Vor der Treppe', (3.4, -1.0, 1.65), (3.4, 5, 2.4))
if __name__ == '__main__':
    from pipeline import run
    SEA = (.24, .5, 1.0)
    amb = [(('AREA', (0, 0, 12.6), 900, SEA), dict(size=9, look=(0, 0, 0)))]
    for x, y, z, p in ((0, -11, 2.5, 60), (-3.7, -3.6, 2.6, 50), (7.6, -1.4, 2.6, 50), (KX, 0, 2.6, 90), (KX, 6.1, 2.4, 110), (KX, 10.7, 2.4, 110), (-3.6, 6.8, 4.6, 40), (6.0, 4.7, 4.9, 40), (0, 0, 3.6, 60), (0, 6.8, -2.6, 160)): amb.append((('POINT', (x, y, z), p, (1, .66, .36) if z > 0 else (.35, .85, 1)), dict(r=.12)))
    pv = [((0, -11.4, 1.65), (0, 0, 2.6)), ((.4, -6.6, 1.65), (0, 4, 3.8)), ((-3.7, -5.05, 2.12), (-3.7, -3.88, .95)), ((KX+2.75, 0, 1.7), (KX-.5, 0, 1.42)), ((1.2, -4.1, 1.62), (2.14, -1.25, 1.5)), ((6.5, -1.65, 1.9), (8.7, -1.72, 1.95)), ((KX, ZY-3.7, 1.72), (KX, ZY, 1.42)), ((-2.85, 5.37, 4.85), (-3.43, 6.45, 3.72)), ((4.93, 3.85, 5.0), (6.0, 4.7, 3.65)), ((0, -1.98, 2.55), (0, -.34, .9)), ((2.6, 6.2, 4.45), (-3, 6.6, 3.8)), ((0, 3.4, 1.65), (0, 8.8, 1.2)), ((KX+.3, ZY-.6, 1.65), (KX, ZY-4.8, 1.4)), ((5.4, -6.0, 1.65), (-2, 3, 2.6))]
    run('level4', build, amb, (0, -2, 2.6), pv)
