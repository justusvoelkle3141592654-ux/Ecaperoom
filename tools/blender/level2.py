"""Level 2 – Die Gärten des ewigen Lichts: Glaskuppel, Beete, Wasserbecken, acht Rätselstationen."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
RO = 15; S1 = lambda a: math.sin(math.radians(a)); C1 = lambda a: math.cos(math.radians(a))
@contextmanager
def ort(th, r):
    with at(S1(th)*r, C1(th)*r, 0, rz=-th): yield
def huelle():
    N = 24
    with group('LM', 'boden'):
        # Boden mit Aussparungen für Becken und Wasserfallbecken
        plate(circle(7.2, 96), [circle(4, 64), rect(-4, 6.4, 4, 7.4)] if False else [circle(4, 64)], .12, 'stonefloor', 'xy') if False else None
        inner = [(7.2*S1(a), 7.2*C1(a)) for a in range(34, 327, 4)]+[(-4, 6.4), (4, 6.4)]
        plate(inner[::-1], [circle(4, 64)], .12, 'stonefloor', 'xy')
        aussen = [(15.2*S1(a), 15.2*C1(a)) for a in range(0, 360, 4)]; loch = [(7.2*S1(a), 7.2*C1(a)) for a in range(34, 327, 4)]+[(-4, 6.4), (-4, 9.9), (4, 9.9), (4, 6.4)]
        plate(aussen, [loch], .12, 'moss', 'xy', y=-.012)
        for th, r1, w in ((180, 14.6, 2.6), (225, 10.4, 1.9), (262, 12, 1.9), (289, 10.6, 1.7), (320, 8.4, 1.8), (45, 11, 1.8), (90, 10.6, 2.0), (135, 10, 1.9), (203, 9, 1.2), (153, 9.6, 1.4)):
            with ort(th, 7.1): plate(rect(-w/2, 0, w/2, r1-7.1), (), .1, 'stonefloor', 'xy', y=.004); [box(.1, r1-7.1, .05, sx*w/2, (r1-7.1)/2, -.02, 'stone', .008) for sx in (-1, 1)]
        for th, r, q in ((225, 10.0, 2.9), (90, 9.6, 2.2), (45, 9.9, 2.1), (135, 9.2, 2.2), (262, 11.2, 1.9), (320, 8.9, 2.0)): plate(circle(q, 40, r*S1(th), r*C1(th)), (), .1, 'stonefloor', 'xy', y=.007)
        lathe([(4, -.9), (4, .42), (4.05, .46), (4.32, .46), (4.36, .42), (4.36, 0)], mat='marble', n=72, a0=-72, a1=252); ring(4.2, .03, 0, 0, .47, 'brass', 72, 8, 'z')
        lathe([(0, -.9), (4, -.9)], mat='tiles', n=64)
        plate(rect(-4, 6.4, 4, 9.9), [], .1, 'rock', 'xy', y=-1.1)
        for x0, y0, x1, y1 in ((-4, 6.4, 4, 6.4), (-4, 6.4, -4, 9.9), (4, 6.4, 4, 9.9)): box(abs(x1-x0) or .1, abs(y1-y0) or .1, 1.15, (x0+x1)/2, (y0+y1)/2, -1.1, 'stone', .01)
        for r0 in (4.75, 7.1): lathe([(r0, .002), (r0+.09, .002)], mat='brass', n=96)
        for k in range(32): 
            with at(rz=k*11.25): box(.035, 2.2, .004, 0, 5.95, 0, 'brass', 0)
        # Steg zur Blume
        box(1.7, 3.1, .3, 0, -2.75, -.16, 'marble', .02); [box(.1, 3.0, .1, sx*.8, -2.72, .14, 'brass', .02) for sx in (-1, 1)]
    with group('LM', 'wand'):
        lathe([(RO, 0), (RO, .95), (RO-.12, 1.0), (RO-.12, 1.06), (RO+.25, 1.06), (RO+.3, 0)], mat='stone', n=96)
        for k in range(N):
            a = (k+.5)*360/N
            with ort(a, RO-.1): box(.42, .3, 1.0, 0, 0, 0, 'marble', .02); collider(4.05, .5, 5, 0, .1, 0)
    prof = [(RO+.04, 1.05), (RO+.04, 3.4)]+[(RO*C1(t), 3.4+8.8*S1(t)) for t in range(6, 84, 6)]
    with group('VC', 'rippen'):
        for k in range(N):
            a = (k+.5)*360/N; tube([(S1(a)*r, C1(a)*r, z) for r, z in prof], .055, 'iron', 6, False)
            if k % 2 == 0: tube([(S1(a)*(r-.09), C1(a)*(r-.09), z) for r, z in prof], .02, 'brass', 5, False)
        for z, r in ((3.4, RO), (3.4+8.8*S1(24), RO*C1(24)), (3.4+8.8*S1(48), RO*C1(48)), (3.4+8.8*S1(66), RO*C1(66)), (3.4+8.8*S1(78), RO*C1(78))): ring(r, .06, 0, 0, z, 'iron', 72, 6, 'z')
        ring(RO-.06, .05, 0, 0, 1.1, 'brass', 96, 8, 'z'); ring(1.5, 0, 0, 0, 12.1, 'brass', 48, axis='z', sq=(.2, .3))
        for k in range(12):   # Zierbögen
            a = k*30
            with ort(a, RO-.02): [ring(.5, .02, 0, 0, 2.3, 'brass_dark', 28, 6, 'y'), ring(.3, .015, 0, 0, 2.3, 'copper', 24, 6, 'y')]
    with group('GLASS', 'kuppel'): lathe(prof+[(RO*C1(84), 3.4+8.8*S1(84)), (0, 12.25)], mat='glass_sea', n=72)
    # Künstliche Sonne im Scheitel
    with group('VC', 'sonne'):
        lathe([(0, -.75), (.4, -.63), (.68, -.3), (.75, 0), (.68, .3), (.4, .63), (0, .75)], 0, 0, 9.4, 'bulb', 32); 
        for rx in (0, 60, 120):
            with at(0, 0, 9.4, rx=rx): ring(1.05, .035, 0, 0, 0, 'brass', 48, 8, 'z')
        for k in range(8):
            with at(0, 0, 9.4, rz=k*45): plate([(1.15, -.09), (1.75, 0), (1.15, .09)], (), .02, 'brass', 'xz'); tube([(1.05, 0, 0), (1.2, 0, 0)], .02, 'brass', 6)
        for k in range(3): a = k*120; tube([(.5*C1(a), .5*S1(a), 10.3), (1.4*C1(a), 1.4*S1(a), 12)], .025, 'brass', 6)
def eingang():
    with at(0, -14.4, 0, rz=180), group('LM', 'eingang'):
        for sx in (-1, 1): box(.5, .7, 3.2, sx*1.35, -.1, 0, 'marble', .03); box(.6, .8, .2, sx*1.35, -.1, 3.2, 'brass', .02)
        plate([(-1.65, 0)]+[(1.65*C1(t), 1.65*S1(t)) for t in range(180, -1, -12)]+[(1.1*C1(t), 1.1*S1(t)) for t in range(0, 181, 12)], (), .7, 'marble', y=-.45) if False else None
        box(3.3, .7, .5, 0, -.1, 3.4, 'marble', .04); box(2.2, .1, 3.2, 0, .3, 0, 'brass_dark', .02)
        for sx in (-1, 1):
            for z in (.3, 1.25, 2.2): plate(rect(sx*.55-.42, z, sx*.55+.42, z+.8), [rect(sx*.55-.36, z+.06, sx*.55+.36, z+.74)], .03, 'brass', y=.2)
        with group('VC'): text('GÄRTEN DES EWIGEN LICHTS', .2, 0, -.46, 3.65, 'brass', .012)
        collider(3.3, .9, 4, 0, 0, 0)
    for sx in (-1, 1): laterne(sx*2.3, -13.2, 2.3)
def felswand():
    with group('LM', 'fels'):
        R.seed(8)
        for x, y, z, sx, sy, sz in ((-3.4, 11.8, 1, 2.3, 2, 3.4), (3.5, 11.9, 1.2, 2.4, 2, 3.6), (-2.2, 12.4, 4.2, 2.2, 1.8, 2.4), (2.3, 12.5, 4.4, 2.3, 1.8, 2.3), (0, 12.8, 5.2, 2.6, 1.6, 2.1), (-5.3, 12.2, .2, 1.8, 1.7, 2.2), (5.4, 12.3, .3, 1.9, 1.6, 2.4), (0, 11.4, 4.1, 1.9, 1.2, .9)): fels(x, y, z, sx, sy, sz, sub=4)
        # Torbogen und Stollen
        for sx in (-1, 1): box(.44, 1.02, 2.24, sx*1.2, 10.3, -.02, 'stone', .04)
        plate([(1.35*C1(t), 1.35*S1(t)) for t in range(0, 181, 12)]+[(.95*C1(t), .95*S1(t)) for t in range(180, -1, -12)], (), 1.0, 'stone', y=0) if False else None
        with at(0, 9.8, 2.2): plate([(1.45*C1(t), 1.2*S1(t)) for t in range(0, 181, 12)]+[(.97*C1(t), .8*S1(t)) for t in range(180, -1, -12)], (), 1.0, 'stone', y=0)
        box(2.0, 3.6, .12, 0, 11.6, -.12, 'stonefloor', 0)
        with at(0, 10.8, 0): [box(.2, 2.6, 3.2, sx*1.05, 1.2, 0, 'rock', .02) for sx in (-1, 1)]; box(2.2, 2.6, .2, 0, 1.2, 3.1, 'rock', .02)
        for x, y, s in ((-3.7, 9.6, .5), (3.6, 9.5, .6), (-3.4, 6.9, .35), (3.5, 7.2, .4), (2.6, 9.4, .4), (-2.5, 9.5, .35)): fels(x, y, -1, s*1.3, s, s*1.4)
    with part('ausgang', 0, 12.6, 0):
        box(1.9, .12, 3.0, 0, 0, 0, 'brass_dark', .02)
        for sx in (-1, 1):
            for z in (.25, 1.15, 2.05): plate(rect(sx*.47-.38, z, sx*.47+.38, z+.75), [rect(sx*.47-.33, z+.05, sx*.47+.33, z+.7)], .03, 'brass', y=-.09)
        ring(.28, .03, 0, -.1, 1.55, 'gold', 32, 8, 'y')
    collider(2, .3, 3, 0, 12.8, 0); collider(3.4, 3, 4, -2.9, 11.5, 0); collider(3.4, 3, 4, 2.9, 11.5, 0); lamp(0, 11.4, 2.5, 30, WARM)
    for k in range(9):       # gläserne Brücke, erscheint bei der Verwandlung
        with part(f'br_{k}', 0, 6.55+k*.4, 0): box(1.7, .37, .07, 0, 0, -.07, 'glas_farbe', .01); [box(.05, .37, .09, sx*.86, 0, -.08, 'brass', .01) for sx in (-1, 1)]
    with group('VC', 'fels'):
        for x in (-3.6, -2.9, 2.9, 3.6): fern(x, 9.7+u(-.2, .3), u(-.2, .1), u(.8, 1.2))
        for x, y, z in ((-4.2, 10.6, 2.9), (4.3, 10.7, 3.2), (-1.8, 11, 5.2), (1.9, 11.1, 5.4), (-3, 10.7, 4.3), (3.2, 10.8, 4.6), (-5.6, 10.8, 1.6), (5.8, 11, 1.9)): fern(x, y, z, u(.9, 1.4), 10, 'leaf3'); busch(x+.3, y-.1, z-.1, .8, 'leaf', 10)
        for x in (-2.2, 2.3, -4.6, 4.7): ranke([(x, 10.2, 5.5), (x+u(-.2, .2), 9.95, 4.2), (x+u(-.3, .3), 9.85, 2.8), (x+u(-.3, .3), 9.8, 1.4)], 20, 1.1, 'leaf')
    with group('LM', 'fels'):
        for sx in (-1, 1): box(3.0, .12, .75, sx*2.6, 6.33, 0, 'marble', .02); box(3.1, .18, .06, sx*2.6, 6.33, .75, 'brass', .02); box(.12, 3.2, .75, sx*4.12, 7.9, 0, 'marble', .02); box(.18, 3.3, .06, sx*4.12, 7.9, .75, 'brass', .02)
def becken():
    """Blume aus Glas in der Mitte."""
    with group('LM', 'boden'):
        lathe([(1.2, -.9), (1.15, -.1), (.95, .12), (.6, .2), (.52, .42), (.46, .5), (0, .5)], mat='marble', n=48)
    with group('VC', 'blume'):
        ring(.95, .03, 0, 0, .14, 'brass', 48, 8, 'z'); lathe([(.46, .5), (.3, .58), (.16, .75), (.1, .95), (.13, 1.02), (.2, 1.06)], mat='brass', n=32)
        for k in range(9): a = k*40+20; tube([(.3*C1(a), .3*S1(a), .55), (.42*C1(a), .42*S1(a), .8), (.2*C1(a), .2*S1(a), 1.0)], .014, 'copper', 6)
        for k in range(12): blade(.55, .13, 80, 40, 0, 0, .55, k*30+15, 'brass_dark', 6)
        for k in range(7): a = -150-k*20; blade(1.0, .3, 30, 78, .1*C1(a+180), .1*S1(a+180), 1.04, 90-(-54+k*18)*.0+(k-3)*24, 'glas_farbe', 8) if False else None
    for i in range(5):       # fünf Glasblätter als Fächer zur Betrachterin
        a = (i-2)*37
        with at(0, 0, 1.08, ry=a):
            with part(f'bt_g8__farbe__{i}', 0, 0, 0):
                blade(1.0, .42, 26, 98, 0, 0, .06, 0, 'glas_farbe', 12, None, .16); tube([(0, 0, 0), (0, -.01, .5), (0, .03, .98)], .008, 'brass', 6)
    with part('g8_herz', 0, -.02, 1.1): lathe([(0, -.09), (.05, -.05), (.075, .01), (.04, .07), (0, .11)], mat='crystal', n=8, smooth=False)
    with part('bt_g8__samen', 0, 0, 1.06): lathe([(.05, 0), (.11, .03), (.15, .09), (.165, .1), (.17, .08), (.12, 0), (.08, -.03)], mat='gold', n=28)
    # Lesepult mit fünf Medaillons am Stegende
    with at(0, -1.45, 0):
        with group('LM', 'boden'): box(1.9, .3, .12, 0, 0, .13, 'granite', .02); [box(.1, .16, .62, sx*.8, .02, .2, 'marble', .02) for sx in (-1, 1)]
        with at(0, 0, .84, rx=-52), group('VC', 'blume'):
            box(1.94, .06, .34, 0, .03, -.17, 'mahogany', .015)
            for i in range(5): ring(.135, .014, (i-2)*.36, -.012, 0, 'brass', 28, 8); canvas(f'g8_{i}', .25, .25, (i-2)*.36, -.012, 0)
        with at(.0, 0, 0): hebel('g8__licht', 1.12, -.05, .8, .26, 'red_paint', False); box(.09, .12, .72, 1.12, 0, .13, 'brass_dark', .015); collider(2.4, .3, .95, 0, 0, 0)
    dokument('glasblume', -.72, -2.1, .24+.01, 20) if False else None
    with at(-1.15, -3.95, 0): 
        with group('VC', 'blume'): standfuss(0, 0, .95, .035); box(.42, .34, .03, 0, 0, .95, 'mahogany', .01)
        dokument('glasblume', 0, 0, .985, 8, True, .24, .32); collider(.4, .4, 1)
    with part('sec_s2_teich', 3.6, 2.12, .465, rz=30): box(.34, .2, .02, 0, 0, 0, 'marble', .006); 
    with at(3.6, 2.12, .485, rz=30), group('VC', 'blume'): pass
    with group('VC', 'pflanzen'):
        for k in range(26):  # Seerosen
            a, r = u(0, 360), u(1.5, 3.6); x, y = r*S1(a), r*C1(a)
            if abs(x) < 1.1 and y < 0: continue
            q = u(.14, .3); lathe([(0, 0), (q*.6, .004), (q, .015)], x, y, -.16+u(0, .01), 'leaf' if k % 2 else 'leaf2', 18, a0=a, a1=a+335)
            if k % 4 == 0: bluete(x+.05, y, -.13, 'pet_rosa' if k % 8 else 'pet_weiss', .11, 9, 40, 'pet_gelb', 40, .5, 2)
        for a in (40, 62, 118, 140, 222, 246, 300, 322): gras(3.65*S1(a), 3.65*C1(a), -.5, 2.2, 16, 'leaf')
    view('g8', 'Blume aus Glas', (0, -3.05, 1.9), (0, -.2, 1.22)); view('nah_teich', 'Beckenrand', (5.1, 3.0, 1.6), (3.6, 2.1, .5))
FARB = ['pet_rosa', 'pet_blau', 'pet_weiss', 'pet_orange', 'pet_gelb']
def blumenuhr():
    with ort(225, 11.2):
        with group('LM', 'stationen'):
            for i in range(5): beet([(-3+i*1.2+.06, -.55), (-3+i*1.2+1.14, -.55), (-3+i*1.2+1.14, .75), (-3+i*1.2+.06, .75)], .46, 'marble')
            box(6.0, .1, .34, 0, -.66, .28, 'mahogany', .015); box(6.06, .13, .04, 0, -.66, .62, 'brass', .01)
        collider(6.1, 1.45, .7, 0, .08, 0)
        for i in range(5):
            x = -2.4+i*1.2
            with group('VC', 'stationen'):
                tube([(x+.42, .6, .4), (x+.42, .6, 1.9), (x+.42, .3, 2.2), (x, .1, 2.2)], .018, 'brass', 8, bend=.18); lathe([(.02, .16), (.1, .1), (.2, 0), (.19, -.01), (.05, .08)], x, .1, 2.04, 'green_paint', 24)
                for k in range(7): blade(u(.3, .45), .14, 70, 50, x+u(-.05, .05), .1+u(-.05, .05), .42, k*51, 'leaf' if i % 2 else 'leaf2', 5)
                for k in range(5): busch(x+u(-.45, .45), .1+u(-.35, .5), .4, .35, 'leaf3', 5)
                tube([(x, .1, .42), (x+.02, .09, .8), (x, .08, 1.12)], .014, 'leaf2', 7)
                schild(f'g1_n{i}', .62, .1, x, -.735, .56)
            with part(f'g1_licht{i}', x, .1, 2.08): lathe([(0, -.05), (.05, -.03), (.06, .02), (0, .05)], mat='bulb', n=16)
            with part(f'zu_{i}', x, .08, 1.12): lathe([(0, -.03), (.045, .01), (.05, .06), (.025, .13), (0, .17)], mat='leaf2', n=12); [blade(.15, .06, -20, 80, 0, 0, .02, k*72, FARB[i], 4) for k in range(5)]
            with part(f'auf_{i}', x, .08, 1.12):
                n = (14, 5, 18, 16, 6)[i]; bluete(0, 0, .03, FARB[i], (.2, .22, .3, .17, .21)[i], n, 22, 'pet_gelb' if i != 1 else 'pet_weiss', 25, (.34, .95, .3, .32, .8)[i], (2, 1, 3, 3, 1)[i])
            taste(f'g1__set__{i}_m1', x-.45, -.72, .43, .036, zeichen='<'); taste(f'g1__set__{i}_1', x+.45, -.72, .43, .036, zeichen='>'); canvas(f'g1_{i}', .7, .2, x, -.716, .43)
        with group('LM', 'stationen'): box(.22, .22, 1.0, 3.35, -.55, 0, 'mahogany', .02)
        hebel('g1__start', 3.35, -.68, .92, .32); schild('g1_h', .36, .09, 3.35, -.68, .62); view('g1', 'Blumenuhr', (.25, -3.75, 1.95), (.25, 0, .92))
    x, y = S1(208)*8.6, C1(208)*8.6; bank(x, y, 152); dokument('gartentagebuch', x+.2, y-.02, .47, 160)
def lichttafel():
    with ort(262, 12.4):
        with group('LM', 'stationen'): box(3.1, .34, .5, 0, .1, 0, 'mahogany', .02); box(2.96, .14, 2.05, 0, .16, .5, 'darkwood', .02); box(3.2, .4, .08, 0, .1, .5, 'marble', .015)
        rahmen('g2', 2.45, 1.75, 0, 0, 1.55, 'brass', .06, .05); anchor('g2_b', 0, -.02, 1.55); collider(3.2, .5, 2.7, 0, .1, 0)
        with group('VC', 'stationen'):
            lathe([(0, 0), (.3, 0), (.3, .06), (0, .1)], 0, .16, 2.55, 'brass', 24); ring(.32, .03, 0, .1, 2.86, 'brass', 40, 8)
            for k in range(7): a = 30+k*20; box(.018, .02, .24, .46*C1(a), .1, 2.86+.46*S1(a)-.12, ('pet_rot', 'pet_orange', 'pet_gelb', 'leaf2', 'pet_blau', 'night', 'pet_rosa')[k], .003)
        with part('g2_prisma', -1.42, -.02, 1.55): plate([(-.1, -.16), (.1, 0), (-.1, .16)], (), .1, 'glas_farbe', y=-.05)
        with part('g2_linse', -1.62, -.02, 1.55): lathe([(0, -.02), (.05, -.013), (.085, 0), (.05, .013), (0, .02)], mat='glas_farbe', n=28, axis='x'); ring(.088, .01, mat='brass', n=28, m=8, axis='x')
        with part('bt_g2__linse', -1.62, -.02, 1.55): ring(.1, .012, mat='brass_dark', n=28, m=8, axis='x'); tube([(0, 0, -.1), (0, 0, -.3)], .012, 'brass', 8)
        view('g2', 'Lichttafel', (0, -2.25, 1.6), (0, 0, 1.55))
def wurzelnetz():
    KN = dict(Q=(3, 0), A=(1, 1), B=(3, 1), C=(5, 1), D=(2, 2), E=(4, 2), b0=(0, 3), b1=(1.5, 3), b2=(3, 3), b3=(4.5, 3), b4=(6, 3)); GR = [('Q', 'A'), ('Q', 'B'), ('Q', 'C'), ('A', 'b0'), ('A', 'D'), ('B', 'D'), ('B', 'E'), ('C', 'E'), ('C', 'b4'), ('D', 'b1'), ('D', 'b2'), ('E', 'b2'), ('E', 'b3'), ('A', 'b1'), ('C', 'b3')]
    with ort(135, 11):
        with group('LM', 'stationen'):
            box(3.9, .16, .5, 0, -.92, 0, 'marble', .02); box(3.9, .9, 1.75, 0, 1.12, 0, 'stone', .02); [box(.16, 2.0, .5, sx*1.9, 0, 0, 'marble', .02) for sx in (-1, 1)]
            with at(0, -.84, .42, rx=-54): box(3.66, .06, 2.02, 0, .3, 0, 'soil', .004)
        with at(0, -.84, .42, rx=-54):       # Schräge: z läuft nach oben, -Y zur Person
            with group('GLASS', 'wurzeln'): box(3.66, .015, 2.02, 0, -.02, 0, 'glass', 0)
            with group('VC', 'stationen'): plate(rect(-1.92, -.06, 1.92, 2.08), [rect(-1.82, .02, 1.82, 2.0)], .1, 'brass', y=-.05); bolts([(sx*1.87, -.055, .1+k*.47) for sx in (-1, 1) for k in range(5)], .016)
            P = lambda k: ((KN[k][0]-3)*.56, .14, .16+KN[k][1]*.6)
            with group('VC', 'stationen'):
                for k in 'ABCDE': x, y, z = P(k); lathe([(0, -.05), (.07, -.04), (.1, 0), (.07, .05), (0, .06)], x, y, z, 'bark', 16, 'y'); text(k, .1, x, .015, z, 'brass', .006)
                x, y, z = P('Q'); ring(.13, .03, x, y, z, 'copper', 28, 8); text('Q', .13, x, .015, z, 'brass', .006)
                for _ in range(40): a = u(-1.75, 1.75); z = u(.1, 1.9); tube([(a, .25, z), (a+u(-.15, .15), .22, z+u(.05, .2)), (a+u(-.2, .2), .26, z+u(.15, .35))], .006, 'bark', 4, False)
            for i, (f, t) in enumerate(GR):
                a, b = Vector(P(f)), Vector(P(t)); m = (a+b)/2+Vector((u(-.03, .03), .03, 0)); pts = [a*(1-s)**2+m*2*s*(1-s)+b*s*s for s in [k/8 for k in range(9)]]
                with part(f'wz_{i}', 0, 0, 0): tube(pts, .026, 'bark', 7, False)
                k = .5 if i not in (5, 13, 14, 10) else .42; q = a.lerp(b, k)
                with part(f'bt_g3__schieber__{i}', q.x, -.045, q.z): lathe([(0, -.03), (.03, -.026), (.042, -.012), (.045, .012)], mat='red_paint', n=20, axis='y'); box(.066, .012, .014, 0, -.03, -.007, 'ivory', .002)
                canvas(f'g3_{i}', .085, .06, q.x+.085, -.036, q.z)
        for i in range(5):
            x = (KN[f'b{i}'][0]-3)*.56
            with group('VC', 'pflanzen'):
                topf(x, 1.02, 1.74, .17, .24, 'rust')
                if i == 0: fern(x, 1.02, 1.93, .75, 13)
                if i == 1: [blade(.75, .05, 25, 82, x+u(-.05, .05), 1.02, 1.93, k*45, 'leaf2', 6) for k in range(8)]; bluete(x, 1.0, 2.6, 'pet_gelb', .14, 6, 50, 'pet_orange', 90, .6); tube([(x, 1.02, 1.93), (x, 1.0, 2.6)], .008, 'leaf2', 5)
                if i == 2: lathe([(0, 0), (.08, .02), (.1, .2), (.08, .42), (0, .5)], x, 1.02, 1.92, 'leaf3', 12); lathe([(0, 0), (.04, .02), (.045, .1), (0, .16)], x+.12, 1.02, 2.12, 'leaf3', 10); tube([(x+.05, 1.02, 2.12), (x+.12, 1.02, 2.14)], .03, 'leaf3', 8); [tube([(x+.09*C1(a), 1.02+.09*S1(a), z), (x+.14*C1(a), 1.02+.14*S1(a), z+.02)], .002, 'ivory', 3, False) for a in range(0, 360, 45) for z in (2.0, 2.1, 2.2, 2.3)]
                if i == 3: [blade(.4, .1, 60, 60, x, 1.02, 1.93, k*72, 'leaf3', 5) for k in range(5)]; tube([(x, 1.02, 1.93), (x+.03, 1.0, 2.35), (x+.16, .95, 2.6)], .007, 'leaf2', 5); [bluete(x+.03+.045*k, .98-.015*k, 2.36+.08*k, 'pet_rosa', .08, 5, 20, 'pet_weiss', 20, .8) for k in range(4)]
                if i == 4: busch(x, 1.02, 1.95, .7, 'leaf2', 22, .7)
            schild(f'g3_p{i}', .46, .12, x, .655, 1.62)
        collider(3.9, 2.1, 1.75, 0, .5, 0); collider(3.9, .4, .5, 0, -.8, 0)
        with group('LM', 'stationen'): box(.24, .24, .85, 2.3, -.7, 0, 'copper', .02)
        with part('bt_g3__fliess', 2.3, -.86, .8): handwheel(.14, 'blue_paint', 5)
        with group('VC', 'stationen'): tube([(2.3, -.6, .7), (2.3, .3, .7), (1.9, .5, .7)], .05, 'copper', 10, bend=.12)
        schild('g3_q', .34, .1, 2.3, -.83, .56); view('g3', 'Wurzelnetz unter Glas', (.15, -2.35, 2.25), (.15, -.05, .98))
        with at(-2.35, -.6, 0): 
            with group('VC', 'stationen'): standfuss(0, 0, 1.0, .035); box(.4, .3, .03, 0, 0, 1, 'mahogany', .01)
            dokument('giessbuch', 0, 0, 1.035, -8, True, .23, .31); collider(.35, .35, 1)
def sonnenstand():
    with ort(90, 11.4):
        with group('LM', 'stationen'):
            box(3.7, .2, 2.75, 0, 1.75, 0, 'plaster', .02); box(3.9, .36, .2, 0, 1.75, 0, 'granite', .02); box(3.9, .3, .1, 0, 1.75, 2.75, 'brass', .02); lathe([(.36, 0), (.32, .08), (.2, .16), (.17, .7), (.24, .78), (.26, .84), (0, .84)], 0, .35, 0, 'marble', 28)
        rahmen('g4', 2.5, 1.95, 0, 1.64, 1.55, 'brass_dark', .04, .04); collider(3.8, .4, 2.8, 0, 1.75, 0); collider(.6, .6, 2, 0, .35, 0)
        with group('VC', 'stationen'):
            with at(0, .35, .86):    # Drahtskulptur
                R.seed(5); ring(.34, .012, 0, 0, .42, 'brass', 40, 6, 'y'); 
                for k in range(17): a, b = [Vector((u(-.34, .34), u(-.25, .25), u(.08, .8))) for _ in (0, 1)]; tube([a, (a+b)/2+Vector((u(-.1, .1), u(-.1, .1), u(-.1, .1))), b], .008, ('copper', 'brass', 'steel')[k % 3], 6)
                tube([(0, 0, 0), (0, 0, .4)], .014, 'brass', 8)
                for k in range(5): a = 18+72*k; tube([(.2*C1(a), .1, .42+.2*S1(a)), (.2*C1(a+144), .1, .42+.2*S1(a+144))], .007, 'gold', 6)
            tube([(-1.95, -.25, .0), (-1.95, -.25, 1.5)]+[(-1.95*C1(t), -.25, 1.5+1.5*S1(t)) for t in range(10, 180, 10)]+[(1.95, -.25, 1.5), (1.95, -.25, 0)], .035, 'brass', 10); [lathe([(.18, 0), (.15, .05), (.05, .1)], sx*1.95, -.25, 0, 'iron', 20) for sx in (-1, 1)]
            for t in range(15, 180, 30): box(.05, .1, .05, -1.95*C1(t), -.25, 1.5+1.5*S1(t)-.025, 'copper', .008)
        with part('g4_sonne', 0, -.25, 2.6): lathe([(0, -.13), (.09, -.09), (.13, 0), (.09, .09), (0, .13)], mat='bulb', n=24); ring(.17, .014, mat='brass', n=32, m=6); [box(.02, .02, .1, 0, 0, .18, 'brass', .003, rz=0) if k == 0 else None for k in range(1)]
        with at(0, -1.35, 0):
            pult(1.7, .42, .78, 22, 'mahogany')
            with auf_pult(.42, .78, 22):
                with group('VC', 'stationen'): box(1.62, .01, .4, 0, .0, .02, 'brass_dark', .003)
                taste('g4__tag__m1', -.68, -.012, .13, .038, zeichen='<'); taste('g4__tag__1', -.22, -.012, .13, .038, zeichen='>'); taste('g4__hoehe__m1', .12, -.012, .13, .038, zeichen='v'); taste('g4__hoehe__1', .42, -.012, .13, .038, zeichen='^'); taste('g4__merken', .68, -.012, .16, .055, 'red_paint', 'o')
                canvas('g4_t', .78, .11, -.45, -.012, .3); canvas('g4_h', .5, .11, .27, -.012, .3); canvas('g4_m', .24, .08, .68, -.012, .3)
        schild('g4_tafel', .95, .32, 1.05, -1.25+.0, .0) if False else None
        with at(-1.35, -1.1, 0):
            with group('VC', 'stationen'): standfuss(0, 0, 1.0, .035); box(.36, .28, .03, 0, 0, 1, 'mahogany', .01)
            dokument('sonnengedicht', 0, 0, 1.035, 6, True, .22, .28); collider(.35, .35, 1)
        view('g4', 'Künstliche Sonne', (0, -3.25, 1.95), (0, .4, 1.38))
def blaettersprache():
    G = [[-1, -1, -1, -1], [1, -1, 1, -1], [1, 0, 0, 1], [-1, 0, 0, -1], [1, 1, 1, 1], [0, 1, -1, 0]]
    with ort(320, 9.4):
        with group('LM', 'stationen'): lathe([(.5, 0), (.4, .06), (.16, .14), (.13, .6), (.3, .74), (1.25, .76), (1.28, .79), (1.25, .82), (0, .82)], mat='mahogany', n=48)
        collider(1.9, 1.9, .82)
        with group('VC', 'pflanzen'):
            topf(0, .45, .82, .24, .3, 'porcelain'); tube([(0, .45, 1.1), (.05, .45, 1.6), (-.03, .45, 2.05)], .03, 'bark', 8)
            for k in range(15): a = k*137.5; z = 1.35+k*.05; blade(u(.55, .8), .2, 60, 45, 0, .45, z, a, 'leaf2' if k % 3 else 'leaf', 7)
            bluete(-.03, .45, 2.1, 'pet_rosa', .16, 22, 35, 'pet_weiss', 10, .18, 3)
        for i, g in enumerate(G):
            a = -125+i*50; x, y = .92*S1(a), -.18-.62*C1(a)
            with part(f'bt_g5__beruehr__{i}', x, y, .82):
                topf(0, 0, 0, .085, .11, 'copper'); tube([(0, 0, .09), (0, 0, .4)], .008, 'leaf2', 6)
                for k, v in enumerate(g):
                    with at(0, 0, .39, ry=(-1 if k < 2 else 1)*(62 if k in (0, 3) else 25)): 
                        tube([(0, 0, 0), (0, 0, .07)], .004, 'leaf2', 4, False)
                    sx = (-1, -1, 1, 1)[k]; z0 = (.32, .42, .42, .32)[k]; L_ = .16
                    with at(sx*.012, 0, z0, rz=-90*sx):
                        an = {1: 58, 0: 4, -1: -52}[v]
                        blade(L_, .075, 14, an, 0, 0, 0, 0, 'leaf' if v < 0 else 'leaf2', 5)
            canvas(f'g5_{i}', .1, .07, x, y-.1, .862, rx=-25)
        with group('VC', 'stationen'): box(.34, .26, .03, .95, .55, .82, 'mahogany', .01)
        dokument('blattbuch', .95, .52, .86, 12, True, .22, .29); taste('g5__leer', 0, -1.12, .885, .035, zeichen='o', rx=-60); schild('g5_s', .5, .1, 0, -1.0, .98, rx=-35); view('g5', 'Tisch der Mimosen', (0, -2.05, 1.85), (0, -.2, 1.05))
def wettermaschine():
    with ort(45, 11.6):
        with group('LM', 'stationen'):
            box(3.0, .9, .12, 0, .2, 0, 'granite', .02); box(2.8, .7, .75, 0, .2, .12, 'green_paint', .03); box(2.9, .8, .06, 0, .2, .87, 'brass', .015); box(2.7, .2, 1.35, 0, .42, .93, 'green_paint', .03); box(2.8, .3, .08, 0, .42, 2.28, 'brass', .02)
        with group('VC', 'stationen'):
            for sx in (-1, 1): lathe([(.26, 0), (.26, .7), (.22, .82), (.1, .88), (0, .9)], sx*1.75, .2, .1, 'copper', 28); ring(.265, .015, sx*1.75, .2, .3, 'brass', 28, 6, 'z'); ring(.265, .015, sx*1.75, .2, .65, 'brass', 28, 6, 'z'); tube([(sx*1.75, .2, 1.0), (sx*1.75, .2, 2.5), (sx*.9, .4, 2.75), (sx*.9, .4, 2.35)], .045, 'copper', 10, bend=.2)
            lathe([(.5, 0), (.52, .05), (.45, .1)], 0, .42, 2.36, 'brass', 32)
            for x in (-.95, .95): ring(.3, .035, x, .3, 1.75, 'brass', 40, 8)
            bolts([(sx*1.28, .31, z) for sx in (-1, 1) for z in (1.0, 1.5, 2.0)], .018)
        with group('GLASS', 'wetter'): lathe([(.46, 0), (.48, .2), (.4, .45), (.22, .62), (0, .67)], 0, .42, 2.44, 'glass', 32)
        for n, x in (('f', -.95), ('w', .95)):
            canvas(f'g6_{n}', .58, .58, x, .29, 1.75)
            with part(f'g6_{n}n', x, .272, 1.75): plate([(-.008, -.05), (.008, -.05), (.002, .22), (-.002, .22)], [], .004, 'red_paint'); cyl(.018, .012, 0, -.01, 0, 'brass', 14, 'y')
        rahmen('g6', .95, .62, 0, .31, 1.75, 'brass', .03, .03)
        for k in range(4):
            x = -.9+k*.6; hebel(f'g6__wetter__{k}', x, -.17, .72, .3, ('ivory', 'blue_paint', 'gold', 'green_paint')[k]); canvas(f'g6_l{k}', .42, .11, x, .305, 1.18)
        taste('g6__leer', 1.26, .3, 1.18, .035, zeichen='o'); collider(3.9, .9, 2.4, 0, .25, 0)
        prop('side_table_01', -2.4, -.5, 0, 10); dokument('wetterbuch', -2.4, -.5, .69, 12, True, .24, .32); view('g6', 'Wettermaschine', (0, -2.35, 1.75), (0, .3, 1.42)); view('nah_kies', 'Kiesbett', (2.6, -1.9, 1.5), (2.75, -.3, .1))
        # Lage im Spiel: src/levels/level2.ts kiesbett()
        with part('it_linsenglas', 2.7, -.25, .09, rx=70): lathe([(0, -.012), (.05, -.007), (.07, 0), (.05, .007), (0, .012)], mat='glas_farbe', n=24, axis='y')
        with group('VC', 'pflanzen'):
            for _ in range(70): fels(2.7+u(-.45, .45), -.2+u(-.4, .4), .02, *[u(.025, .06) for _ in range(3)], sub=1)
def herbarium():
    with ort(289, 12.2):
        W_, D_ = 2.3, 1.75
        with group('LM', 'haus'):
            box(2*W_+.2, 2*D_+.2, .06, 0, 0, 0, 'woodfloor', 0)
            box(2*W_+.2, .14, 2.7, 0, D_, 0, 'darkwood', .01); [box(.14, 2*D_, 2.7, sx*W_, 0, 0, 'darkwood', .01) for sx in (-1, 1)]; [box(W_-.9, .14, 2.7, sx*(.9+W_)/2, -D_, 0, 'darkwood', .01) for sx in (-1, 1)]; box(1.84, .14, .5, 0, -D_, 2.2, 'darkwood', .01)
            for sx in (-1, 1): box(.12, .2, 2.75, sx*.96, -D_, 0, 'mahogany', .015)
            box(2*W_+.3, .25, .12, 0, -D_, 2.7, 'mahogany', .02); box(2*W_+.3, .25, .12, 0, D_, 2.7, 'mahogany', .02); [box(.25, 2*D_, .12, sx*W_, 0, 2.7, 'mahogany', .02) for sx in (-1, 1)]
            for sg in (-1, 1): 
                with at(0, 0, 3.75, rx=0): plate([(-W_-.1, -1.0), (W_+.1, -1.0), (0, 0)], (), .1, 'darkwood', y=sg*D_-.05)
            plate(rect(-W_+.08, .02, W_-.08, .9), (), .02, 'mahogany', y=D_-.09)
        with group('VC', 'haus'):
            for k in range(6): t = -D_+k*2*D_/5; [tube([(sx*(W_+.15), t, 2.75), (0, t, 3.85)], .035, 'mahogany', 6) for sx in (-1, 1)]
            tube([(0, -D_-.1, 3.85), (0, D_+.1, 3.85)], .05, 'brass', 8); text('HERBARIUM', .17, 0, -D_-.1, 2.45, 'brass', .01)
            prop('wooden_bookshelf_worn', -W_+.28, .2, .06, 90, .82); prop('vintage_cabinet_01', W_-.42, .9, .06, -90, .75, 6000); prop('WoodenTable_01', -.2, -.35, .06, 0, .8) if False else None
            for k, m in enumerate(('ceramic_pot', 'planter_pot_clay', 'topf')): 
                if m != 'topf': prop(m, W_-.35, -.55-k*.42, .06, k*40, .8, 1500, False)
        with group('GLASS', 'haus'): [plate([(0, 0), (0, 0), (0, 0)], (), 0, 'glass') if False else None]
        for i in range(6):
            x = -.62+(i % 3)*.62; z = 2.02-(i//3)*.86
            with at(0, D_-.1, 0): rahmen(f'g7_b{i}', .46, .54, x, 0, z, 'mahogany', .03, .025); schild(f'g7_n{i}', .5, .1, x, -.005, z-.37)
        with at(1.38, D_-.12, 0):
            with group('VC', 'haus'): box(.62, .3, .95, 0, -.12, .06, 'mahogany', .02); [box(.26, .02, .14, sx*.14, -.275, .16+k*.17, 'darkwood', .008) for sx in (-1, 1) for k in range(5)]; [lathe([(0, -.02), (.012, -.015), (.012, 0)], sx*.14, -.285, .23+k*.17, 'brass', 10, 'y') for sx in (-1, 1) for k in range(5)]; collider(.62, .3, 1, 0, -.12, 0)
            hebel('g7__pruefen', 0, -.02, 1.32, .24, 'gold'); schild('g7_h', .4, .09, 0, 0, 1.6)
            with part('g7_fach', 0, -.29, 1.02): lathe([(0, -.05), (.03, -.02), (.045, .01), (.02, .045), (0, .06)], mat='crystal', n=8, smooth=False)
        with at(-1.38, D_-.45, 0):
            with group('VC', 'haus'): standfuss(0, 0, .95, .035); box(.42, .34, .03, 0, 0, .95, 'mahogany', .01)
            dokument('katalog', 0, 0, .985, -10, True, .25, .33); collider(.35, .35, 1)
        lamp(0, 0, 2.55, 45, WARM); lamp(0, .9, 2.5, 25, WARM)
        with group('VC', 'haus'): lathe([(.02, .14), (.12, .06), (.16, 0)], 0, .2, 2.5, 'brass', 20); lathe([(0, -.07), (.06, -.04), (.06, .03), (0, .06)], 0, .2, 2.48, 'bulb', 14); tube([(0, .2, 2.6), (0, .2, 3.8)], .008, 'brass', 5)
        for sx, k in ((-1, 'l'), (1, 'r')):
            with part(f'door_herbar_{k}', sx*.9, -D_, .06):
                box(.88, .06, 2.12, -sx*.45, 0, 0, 'green_paint', .01); [plate(rect(-sx*.45-.34, z, -sx*.45+.34, z+h), [rect(-sx*.45-.29, z+.05, -sx*.45+.29, z+h-.05)], .02, 'mahogany', y=yy) for z, h in ((.12, .8), (1.02, .95)) for yy in (-.045, .065)]; lathe([(0, -.09), (.025, -.08), (.03, -.05), (.012, -.03)], -sx*.8, 0, 1.0, 'brass', 14, 'y')
        anchor('door_herbar', 0, -D_, 0)
        with part('efeu', 0, -D_-.1, 0):
            for k in range(9): x = -1.0+k*.25; ranke([(x, 0, 2.6), (x+u(-.2, .2), -.03, 1.8), (x+u(-.25, .25), -.03, 1.0), (x+u(-.3, .3), 0, .15)], 26, 1.0, 'leaf3', .01)
        with group('VC', 'pflanzen'):
            for x in (-1.7, -1.35, 1.4, 1.75): ranke([(x, -D_-.1, 2.7), (x+u(-.2, .2), -D_-.12, 1.7), (x+u(-.2, .2), -D_-.12, .4)], 24, 1.1, 'leaf', .01)
            for x in (-2.0, 2.0): fern(x, -D_-.4, 0, .9)
        view('g7', 'Herbarium', (0, -.35, 1.65), (0, D_, 1.52)); view('r_herbar', 'Gartenhaus', (0, -D_-.6, 1.65), (0, 1, 1.4))
        with part('it_linsenring', 2.75, -D_+.1, .02) if False else group(): pass
def garten():
    R.seed(77)
    BE = [(151, 173), (187, 207), (243, 254), (304, 331), (27, 34), (56, 78), (102, 122)]
    for a0, a1 in BE:
        with group('LM', 'beete'): bogenbeet(11.4 if (a0, a1) != (304, 331) else 11.9, 14.7, a0, a1, .36, 8)
        n = int((a1-a0)*1.5)
        with group('VC', 'pflanzen'):
            for k in range(n):
                a = u(a0+1.5, a1-1.5); r = u(11.8, 14.3); x, y = r*S1(a), r*C1(a); q = R.random()
                (fern(x, y, .3, u(.9, 1.5)) if q < .42 else busch(x, y, .3, u(.8, 1.5), 'leaf' if q < .5 else 'leaf2', 14) if q < .66 else gras(x, y, .3, u(1.2, 2), 16) if q < .82 else busch(x, y, .3, .8, 'leaf3', 10))
                if q > .7: [bluete(x+u(-.3, .3), y+u(-.3, .3), .3+u(.35, .7), R.choice(FARB+['pet_rot']), u(.06, .1), 7, 25, 'pet_gelb', 20, .6) for _ in range(3)]
            m = (a0+a1)/2
            if a1-a0 > 14:
                palme(13.2*S1(m-4), 13.2*C1(m-4), .3, u(3.8, 5.2)); banane(12.7*S1(m+5), 12.7*C1(m+5), .3, u(1.1, 1.5), 'leaf' if a0 % 2 else 'leaf2')
            elif a1-a0 > 8: banane(13.3*S1(m), 13.3*C1(m), .3, 1.4)
    for a in (180-24, 180+24, 247, 112, 67):       # runde Beete mit Palmen im Innenring
        x, y = 8.9*S1(a), 8.9*C1(a)
        with group('LM', 'beete'): lathe([(1.0, 0), (1.0, .4), (.97, .45), (.84, .45), (.82, .36)], x, y, 0, 'marble', 36); cyl(.84, .03, x, y, .34, 'soil', 30)
        with group('VC', 'pflanzen'):
            palme(x, y, .34, u(3.6, 4.6), .9)
            for k in range(7): b = k*51; (fern if k % 2 else busch)(x+.5*S1(b), y+.5*C1(b), .34, .6)
            for k in range(9): b = k*40+9; bluete(x+.68*S1(b), y+.68*C1(b), .5+u(0, .12), R.choice(FARB), .07, 7, 25, 'pet_gelb', 20, .6); blade(.18, .05, 40, 70, x+.68*S1(b), y+.68*C1(b), .35, b*3, 'leaf2', 3)
    frei = [(225, 10.4, 3.5), (262, 11.6, 2.2), (289, 12.2, 3.4), (320, 9.2, 2.4), (45, 11, 2.6), (90, 11, 2.7), (135, 10.6, 3.0), (172, 10.2, 1.8)]
    with group('VC', 'pflanzen'):                 # Rasen, Farne und Blumen zwischen den Wegen
        k = 0
        while k < 230:
            a, r = u(0, 360), u(7.5, 11.2); x, y = r*S1(a), r*C1(a); w = lambda t, r1, b: r < r1+.3 and abs((a-t+180) % 360-180)*pi/180*r < b
            if (a > 326 or a < 34) or any((x-q*S1(t))**2+(y-q*C1(t))**2 < d*d for t, q, d in frei) or any(w(*z) for z in ((180, 15, 1.6), (225, 11, 1.2), (262, 12, 1.2), (289, 11, 1.1), (320, 9, 1.2), (45, 11, 1.2), (90, 11, 1.3), (135, 10, 1.2), (203, 9, .9), (153, 10, 1), (243.5, 10.4, .7))) or any((x-8.9*S1(t))**2+(y-8.9*C1(t))**2 < 1.3 for t in (156, 204, 247, 112, 67)): continue
            k += 1; q = R.random()
            if q < .5: gras(x, y, 0, u(.5, 1.1), 10, 'leaf2' if q < .3 else 'leaf')
            elif q < .72: fern(x, y, 0, u(.5, .95), 9, 'leaf' if q < .62 else 'leaf3')
            elif q < .85: busch(x, y, 0, u(.5, .9), 'leaf', 12)
            else: c = R.choice(FARB+['pet_rot']); [(bluete(x+dx, y+dy, h, c, .055, 7, 25, 'pet_gelb', 20, .6), blade(h*.9, .02, 5, 88, x+dx, y+dy, 0, 0, 'leaf2', 3)) for dx, dy, h in [(u(-.25, .25), u(-.25, .25), u(.18, .4)) for _ in range(5)]]
        for _ in range(16): a = u(34, 326); r = 7.35; fels(r*S1(a), r*C1(a), -.03, u(.1, .22), u(.1, .2), u(.08, .16), 'rock', sub=2)
    for a, m in ((192, 'potted_plant_04'), (168, 'anthurium_botany_01'), (282-9, 'pachira_aquatica_01'), (304, 'calathea_orbifolia_01'), (78.5, 'anthurium_botany_01'), (101.5, 'potted_plant_04'), (123, 'calathea_orbifolia_01'), (149, 'pachira_aquatica_01')):
        x, y = 11*S1(a), 11*C1(a); d = ph(m, 7000)[1]; s = min(1.3/d.z, .8/max(d.x, d.y)*1.4); topf(x, y, 0, .24, .34, 'copper' if a % 2 else 'porcelain') if m in ('anthurium_botany_01', 'calathea_orbifolia_01', 'pachira_aquatica_01') else None; prop(m, x, y, .28 if m in ('anthurium_botany_01', 'calathea_orbifolia_01', 'pachira_aquatica_01') else 0, a*7, s, 7000, False); box_col(x, y, .45, .45, 1)
    for k in (6, 18, 3, 21, 12, 9, 15, 0):         # Kletterpflanzen an den Rippen
        a = (k+.5)*15; P = [(S1(a)*r, C1(a)*r, z) for r, z in [(RO-.15, .9), (RO-.15, 2.2), (RO-.15, 3.4)]+[((RO-.15)*C1(t), 3.4+8.7*S1(t)) for t in (12, 24, 36)]]
        with group('VC', 'pflanzen'): ranke(P, 12, 1.4)
    for k in range(10):                             # Blumenampeln
        a = k*36+10; r = 9.6; x, y = r*S1(a), r*C1(a); zt = 3.4+8.8*math.sin(math.acos(r/RO)); z = 3.7+(k % 3)*.35
        with group('VC', 'pflanzen'): tube([(x, y, z+.5), (x, y, zt)], .008, 'brass', 4, False); lathe([(0, 0), (.15, .03), (.24, .16), (.25, .2)], x, y, z, 'copper', 18); [tube([(x+.24*C1(b), y+.24*S1(b), z+.2), (x, y, z+.5)], .005, 'brass', 4, False) for b in (0, 120, 240)]; [blade(u(.4, .7), .07, 110, u(0, 40), x, y, z+.18, b, 'leaf2' if b % 40 else 'leaf', 6) for b in range(0, 360, 20)]
    for a, r in ((180-13, 9.4), (180+13, 9.4), (247-12, 7.6), (300, 8.4), (50, 8.2), (112, 6.9)): laterne(r*S1(a), r*C1(a), 2.5, 60)
    for a, r in ((160, 6.6), (68, 6.7), (285, 6.6)): bank(r*S1(a), r*C1(a), -a+180)
    x, y = 6.6*S1(285), 6.6*C1(285); dokument('edgar_brief', x, y, .47, 70)
    # Arbeitstisch und Werkzeug
    x, y = 9.4*S1(152-9), 9.4*C1(152-9); 
    with ort(172, 10.2): prop('WoodenTable_03', 0, 0, 0, 0, 1.0); d = ph('WoodenTable_03')[1]; z = d.z; prop('watering_can_metal_01', -.35, .05, z, 30, .9, 3000, False); prop('ceramic_pot', .3, .1, z, 0, .7, 1500, False); prop('trowel_01', .05, -.12, z, 60, 1, 1500, False); prop('garden_gloves_01', .45, -.15, z, 20, 1, 2500, False); prop('wicker_basket_01', -.9, 0, 0, 0, .8, 3000)
    with ort(172, 10.2):
        with part('it_linsenring', -.1, -.2, z+.012, rx=90): ring(.075, .009, mat='brass', n=32, m=8)
        with part('it_kanne', .75, -.25, 0): prop_teil('watering_can_metal_01', 1.0)
        view('nah_giess', 'Gärtnertisch', (0, -1.25, 1.7), (0, 0, z))
    with ort(243.5, 10.4):     # Bienenkorb
        with group('VC', 'pflanzen'): box(.6, .5, .5, 0, 0, 0, 'mahogany', .02); collider(.6, .5, 1.1)
        with part('sec_s2_bienen', 0, 0, .5): lathe([(.27, 0), (.29, .08), (.28, .2), (.25, .32), (.18, .43), (.08, .5), (0, .52)], mat='ivory', n=28); [ring(r, .018, 0, 0, z, 'ivory', 28, 6, 'z') for r, z in ((.285, .05), (.29, .12), (.284, .19), (.262, .27), (.225, .35), (.165, .43))]; lathe([(0, -.01), (.045, -.01), (.05, .01)], 0, -.285, .09, 'black', 16, 'y')
        view('nah_korb', 'Bienenkorb', (0, -1.4, 1.5), (0, 0, .7))
    with part('sec_s2_fels', -5.15, 10.72, 1.15, rz=8): fels(0, 0, 0, .24, .14, .2, 'moss', sub=2)
    view('nah_fels', 'Felswand', (-5.0, 9.0, 1.6), (-5.1, 10.7, 1.15))
def lose():
    for i, (m, a, r, s) in enumerate((('wooden_bucket_01', 166, 9.6, .9), ('ceramic_pot', 146, 9.3, .8), ('wooden_stool_01', 180-31, 10.2, .9), ('planter_pot_clay', 232, 8.6, .7), ('wicker_basket_01', 300, 9.2, .7), ('wooden_stool_01', 312, 7.8, .85), ('ceramic_pot', 55, 9.4, .7), ('wooden_bucket_01', 118, 8.0, .8))): prop(m, r*S1(a), r*C1(a), .015, a*3, s, 1500, False, name=f'dyn_{m}_{i}')
def prop_teil(m, s):
    me, d = ph(m, 3000); _frame_push = lib_scale(s); c = me.copy(); c.transform(_frame_push); import lib; lib.target().from_mesh(c); bpy.data.meshes.remove(c)
def lib_scale(s): return Matrix.Scale(s, 4)
def teile():
    with at(0, 0, -60):
        x = [0]
        def L_(n): x[0] += 3; return part('lib_'+n, x[0], 0, 0)
        with L_('spiegel'): cyl(.028, .02, 0, -.0, 0, 'brass', 18, 'y'); box(.25, .03, .016, 0, -.035, -.008, 'brass', .003); box(.245, .012, .01, 0, -.056, -.005, 'spiegel', .001); cyl(.02, .05, 0, -.055, 0, 'brass', 14, 'y')
        with L_('kristall'): lathe([(0, -.075), (.05, -.03), (.055, .02), (0, .09)], mat='glas_farbe', n=6, smooth=False); ring(.06, .008, 0, 0, 0, 'brass', 20, 6, 'z')
        with L_('linsenglas'): lathe([(0, -.012), (.05, -.007), (.07, 0), (.05, .007), (0, .012)], mat='glas_farbe', n=28, axis='y')
        with L_('linsenring'): ring(.075, .009, mat='brass', n=32, m=8)
        with L_('linse'): lathe([(0, -.012), (.05, -.007), (.07, 0), (.05, .007), (0, .012)], mat='glas_farbe', n=28, axis='y'); ring(.075, .009, mat='brass', n=32, m=8)
        with L_('kanne'): prop_teil('watering_can_metal_01', 1)
        with L_('samen'): lathe([(0, -.05), (.028, -.025), (.04, .008), (.02, .04), (0, .06)], mat='crystal', n=8, smooth=False)
        with L_('biene'):
            lathe([(0, -.05), (.014, -.045), (.022, -.02), (.02, .005), (.01, .012)], mat='gold', n=14, axis='y'); lathe([(.012, .012), (.018, .02), (.014, .034), (0, .04)], mat='brass_dark', n=14, axis='y'); [ring(.0215, .003, 0, y, 0, 'black', 14, 6, 'y') for y in (-.035, -.022, -.009)]
            for sx in (-1, 1): blade(.055, .024, 10, 20, sx*.006, -.0, .016, -sx*70, 'glas_farbe', 4); [tube([(sx*.012, y, -.01), (sx*.03, y, -.012), (sx*.034, y+.004, -.026)], .0015, 'black', 4) for y in (0, .01, .02)]
def build():
    import lib
    huelle(); eingang(); felswand(); becken(); blumenuhr(); lichttafel(); wurzelnetz(); sonnenstand(); blaettersprache(); wettermaschine(); herbarium(); garten(); lose(); teile()
    for p, w, c, r in ((Vector((0, 0, 8.2)), 5200, (1, .86, .62), .7),): lib.lights.append((p, w, c, r))
    for k in range(6): a = k*60; lib.lights.append((Vector((7*S1(a), 7*C1(a), 7.2)), 420, (1, .88, .68), .5))
    view('start', 'Aufzug', (0, -12.6, 1.65), (0, 0, 1.6)); view('mitte', 'Steg am Becken', (0, -5.2, 1.65), (0, 0, 1.4)); view('west', 'Westseite', (-6, -2, 1.65), (-12, -1, 1.5)); view('ost', 'Ostseite', (6, 0, 1.65), (12, 0, 1.4)); view('nord', 'Wasserfall', (1.8, 5.3, 1.65), (0, 10, 2)); view('nordwest', 'Nordwesten', (-5, 4.4, 1.65), (-9, 7, 1.4)); view('nordost', 'Nordosten', (5, 5, 1.65), (9, 9, 1.4)); view('suedost', 'Südosten', (5.4, -5.4, 1.65), (8, -8, 1.1)); view('suedwest', 'Südwesten', (-5.2, -5.4, 1.65), (-8, -8, 1.1)); view('nah_brief', 'Steinbank', (-5.2, 1.6, 1.6), (-6.4, 1.7, .5)); view('nah_tagebuch', 'Bank an der Blumenuhr', (-4.6, -6.2, 1.6), (S1(208)*8.6, C1(208)*8.6, .5))
if __name__ == '__main__':
    from pipeline import run
    SEA = (.22, .62, .85)
    amb = [(('AREA', (0, 0, 22), 7500, (.30, .72, .9)), dict(size=16, look=(0, 0, 0)))]+[(('AREA', (24*S1(a), 24*C1(a), 7), 1500, SEA), dict(size=8, look=(0, 0, 2))) for a in range(0, 360, 60)]
    for x, y, z, p in ((0, -13, 2.6, 60), (0, 0, 2.4, 40)): amb.append((('POINT', (x, y, z), p, (1, .6, .28)), dict(r=.12)))
    for a, r in ((225, 9.5), (262, 11), (135, 9.6), (90, 10), (320, 8.4), (45, 10), (289, 12)): amb.append((('POINT', (S1(a)*r, C1(a)*r, 2.4), 26, (1, .6, .28)), dict(r=.12)))
    pv = [((0, -12.6, 1.7), (0, 2, 2.6)), ((5, -3, 1.7), (-9, 4, 2)), ((0, -3.05, 1.9), (0, -.2, 1.2)), ((-5, -5, 1.9), (-8, -8, .9)), ((-9.6, -1.4, 1.65), (-12.4, -1.7, 1.5)), ((6.1, -6.1, 2.2), (7.8, -7.8, .9)), ((8.1, 0, 1.9), (12, 0, 1.35)), ((-4.8, 5.6, 1.9), (-6.1, 7.2, 1)), ((6.6, 6.6, 1.75), (8.4, 8.4, 1.4)), ((-11.2, 3.86, 1.65), (-13.2, 4.6, 1.5)), ((2, 5.2, 1.7), (0, 10.5, 2.3))]
    run('level2', build, amb, (0, -6, 2.4), pv)
